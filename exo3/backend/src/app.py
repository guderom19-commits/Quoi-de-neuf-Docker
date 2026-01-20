import os
import requests
from flask import Flask, jsonify
from flask_cors import CORS

TOR_PROXY = os.environ.get("TOR_PROXY", "socks5h://tor:9050")

app = Flask(__name__)
CORS(app)

session = requests.Session()
session.proxies = {
    "http": TOR_PROXY,
    "https": TOR_PROXY,
}

@app.get("/api/users")
def users():
    r = session.get("https://randomuser.me/api/?results=10", timeout=30)
    data = r.json()

    results = []
    for u in data.get("results", []):
        results.append({
            "name": f"{u['name']['first']} {u['name']['last']}",
            "photo": u["picture"]["large"]
        })

    return jsonify(results)

@app.get("/api/ip")
def ip():
    r = session.get("https://api.ipify.org?format=json", timeout=30)
    return jsonify(r.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
