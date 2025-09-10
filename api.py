# api_server.py
from flask import Flask, request, jsonify
import pandas as pd
from get_pb import scrape_world_athletics_pbs  # a fenti modulból importálunk

app = Flask(__name__)

@app.get("/health")
def health():
    return "ok", 200

@app.post("/get_pb")
def get_pb():
    try:
        data = request.get_json(force=True) or {}
        url = (data.get("url") or "").strip()
        wait_sec = int(data.get("wait_sec") or 45)

        if not url:
            return jsonify({"error": "missing url"}), 400

        rows = scrape_world_athletics_pbs(url, wait_sec=wait_sec)
        if not rows:
            return jsonify([]), 200  # Mindig lista!

        df = pd.DataFrame(rows)
        for c in ["Discipline", "Performance", "Date", "Score"]:
            if c not in df.columns:
                df[c] = None

        out = df[["Discipline", "Performance", "Date", "Score"]].to_dict(orient="records")
        return jsonify(out), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Fejlesztéshez
    app.run(host="127.0.0.1", port=5000, debug=True)
