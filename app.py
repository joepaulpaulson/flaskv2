from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    """Return a simple welcome message."""
    return "Hello, Flask!"


@app.route("/health")
def health():
    """Return application health status."""
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(debug=True)
