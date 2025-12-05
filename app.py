from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "flask microservice"})

@app.route("/add/<int:a>/<int:b>", methods=["GET"])
def add(a, b):
    return jsonify({"a": a, "b": b, "result": a + b})

@app.route("/multiply", methods=["POST"])
def multiply():
    data = request.json
    a = data.get("a")
    b = data.get("b")
    return jsonify({"a": a, "b": b, "result": a * b})

@app.route("/echo", methods=["POST"])
def echo():
    data = request.json
    return jsonify({"you_sent": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)