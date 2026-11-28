
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>My DevOps CI/CD Project</h1>
    <p>Application successfully deployed using Docker and GitHub Actions!</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "devops-cicd-project"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
