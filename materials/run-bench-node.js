// Runs assets/appsflyer-bench.js on materials/kettle-rows.json in node and prints the whole canon as JSON
// (compare with: python3 bench_ref.py --json). Used by compare-canon.py.
const path = require("path");
const E = require(path.join(__dirname, "..", "assets", "appsflyer-bench.js"));
const D = require(path.join(__dirname, "kettle-rows.json"));
console.log(JSON.stringify(E.canon(D)));
