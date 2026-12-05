"""Flask frontend/backend entry point for the Disk Scheduling Simulator."""
from flask import Flask, render_template, request, jsonify
from disk_algorithms import simulate_all, validate_input

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/simulate")
def simulate():
    data = request.get_json(silent=True) or {}
    try:
        start = int(data["head"])
        requests_list = [int(x.strip()) for x in data["requests"].split(",") if x.strip()]
        low, high = int(data["min_cylinder"]), int(data["max_cylinder"])
        direction = data["direction"]
        validate_input(start, requests_list, low, high, direction)
        return jsonify({"results": simulate_all(start, requests_list, low, high, direction),
                        "input": {"head": start, "requests": requests_list,
                                  "min_cylinder": low, "max_cylinder": high,
                                  "direction": direction}})
    except (KeyError, TypeError, ValueError) as exc:
        return jsonify({"error": str(exc) or "Please check your inputs."}), 400

if __name__ == "__main__":
    app.run(debug=True)
