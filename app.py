from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Flask Backend is Running!",
        "status": "success"
    })

@app.route("/health")
def health():
    return jsonify({
        "service": "Flask Backend",
        "status": "healthy"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
