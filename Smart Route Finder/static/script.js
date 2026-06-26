let map = L.map('map').setView([21.19, 81.28], 13);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);
let routeLine;
const places = [
    "Durg Railway Station",
    "Civil Lines",
    "Supela",
    "Padmanabhpur",
    "Pulgaon",
    "Borsi",
    "Power House",
    "Nehru Nagar",
    "Smriti Nagar",
    "Bhilai Steel Plant"
];
places.forEach(p => {
    document.getElementById("start").innerHTML += `<option>${p}</option>`;
    document.getElementById("end").innerHTML += `<option>${p}</option>`;
});
async function getRoute(start, end) {
    let url = 
`https://router.project-osrm.org/route/v1/driving/${start[1]},${start[0]};${end[1]},${end[0]}?overview=f
ull&geometries=geojson`;
    let res = await fetch(url);
    let data = await res.json();
    return {
        coords: data.routes[0].geometry.coordinates.map(c => [c[1], c[0]]),
        distance: data.routes[0].distance / 1000
    };
}
async function findRoute() {
    let s = document.getElementById("start").value;
    let e = document.getElementById("end").value;
    let res = await fetch("/compare", {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body: JSON.stringify({start:s,end:e})
    });
    let data = await res.json();
    let route = await getRoute(data.coords[s], data.coords[e]);
    if (routeLine) map.removeLayer(routeLine);
    routeLine = L.polyline(route.coords, {
        color:'#3b82f6',
        weight:6
    }).addTo(map);
    map.fitBounds(routeLine.getBounds());
    document.getElementById("km").innerText =
        "Distance: " + route.distance.toFixed(2) + " km";
    document.getElementById("dijkstraCard").innerHTML =
       `<h4>🔶 Dijkstra</h4>
         Time: ${data.dijkstra.time} ms<br>
         Nodes: ${data.dijkstra.nodes}`;
    document.getElementById("astarCard").innerHTML =
       `<h4>🔷 A*</h4>
         Time: ${data.astar.time} ms<br>
         Nodes: ${data.astar.nodes}`;
    document.getElementById("winnerCard").innerText =
    data.astar.time < data.dijkstra.time
        ? "🏆 A* Wins"
        : "🏆 Dijkstra Wins";
}
