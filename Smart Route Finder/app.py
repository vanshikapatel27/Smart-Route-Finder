from flask import Flask, render_template, request, jsonify
from dijkstra import dijkstra
from astar import astar
import time

app = Flask(__name__)
#  COMPLEX GRAPH (fully connected)
graph = {
    "Durg Railway Station": {
        "Civil Lines": 3,
        "Supela": 7
    },
    "Civil Lines": {
        "Durg Railway Station": 3,
        "Nehru Nagar": 4,
        "Padmanabhpur": 2
    },
    "Supela": {
        "Durg Railway Station": 7,
        "Power House": 3,
        "Padmanabhpur": 5
    },
    "Padmanabhpur": {
        "Civil Lines": 2,
        "Supela": 5,
        "Pulgaon": 4
    },
    "Pulgaon": {
        "Padmanabhpur": 4,
        "Borsi": 6
    },
    "Borsi": {
        "Pulgaon": 6,
        "Power House": 4
    },
    "Power House": {
        "Supela": 3,
        "Borsi": 4,
        "Nehru Nagar": 6,
        "Bhilai Steel Plant": 3
    },
    "Nehru Nagar": {
        "Civil Lines": 4,
        "Power House": 6,
        "Smriti Nagar": 3,
        "Bhilai Steel Plant": 7
    },
    "Smriti Nagar": {
        "Nehru Nagar": 3,
        "Bhilai Steel Plant": 2
    },
    "Bhilai Steel Plant": {
        "Power House": 3,
        "Nehru Nagar": 7,
        "Smriti Nagar": 2
    }
}
#  Coordinates (for map routing)
coords = {
    "Durg Railway Station": [21.1905, 81.2849],
    "Civil Lines": [21.2000, 81.2800],
    "Supela": [21.2100, 81.3300],
    "Padmanabhpur": [21.1950, 81.2900],
    "Pulgaon": [21.1850, 81.3000],
    "Borsi": [21.1800, 81.3200],
    "Power House": [21.2300, 81.3400],
    "Nehru Nagar": [21.2200, 81.3000],
    "Smriti Nagar": [21.2400, 81.3200],
    "Bhilai Steel Plant": [21.2500, 81.3600]
}
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/compare", methods=["POST"])
def compare():
    data = request.json
    start = data.get("start")
    end = data.get("end")
    if start not in graph or end not in graph:
        return jsonify({"error": "Invalid location"}), 400
    try:
        # Dijkstra
        t1 = time.perf_counter()
        _, dist_d, nodes_d = dijkstra(graph, start, end)
        t2 = time.perf_counter()

        t3 = time.perf_counter()
        _, dist_a, nodes_a = astar(graph, start, end)
        t4 = time.perf_counter()
        
        if dist_d == float('inf') or dist_a == float('inf'):
            return jsonify({"error": "No path found"}), 200
        return jsonify({
            "dijkstra": {
                "distance": dist_d,
                "nodes": nodes_d,
                "time": round((t2 - t1) * 1000, 4)
            },
            "astar": {
                "distance": dist_a,
                "nodes": nodes_a,
                "time": round((t4 - t3) * 1000, 4)
            },
            "coords": coords
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
if __name__ == "__main__":
    app.run(debug=True)