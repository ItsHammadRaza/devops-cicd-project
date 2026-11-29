
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Welcome to My DevOps Project!</h1>
    <p>This application is deployed on AWS EC2.</p>
    <p>Docker is used for containerization.</p>
    <p>GitHub Actions automates the CI/CD pipeline.</p>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "devops-cicd-project"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
