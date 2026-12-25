
import os

from flask import Flask, jsonify, request

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "1.0.0")

HEALTH_STATUS = "healthy"
HEALTH_HTTP_CODE = 200

@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Python Web App</title>
    </head>
    <body>
        <h1>Hello from Python Web App!</h1>
        <p>Application is running.</p>
        <p>Version: """ + VERSION + """</p>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "code": HEALTH_HTTP_CODE,
        "status": HEALTH_STATUS
    }), HEALTH_HTTP_CODE

@app.route("/health/config", methods=["POST"])
def health_config():
    global HEALTH_STATUS, HEALTH_HTTP_CODE

    data = request.get_json(silent=True) or {}

    status = data.get("status", HEALTH_STATUS)
    code = data.get("code", HEALTH_HTTP_CODE)

    if status not in ["healthy", "unhealthy"]:
        return jsonify({"error": "Invalid status"}), 400

    try:
        code = int(code)
        if not 100 <= code <= 599:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid HTTP status code"}), 400

    HEALTH_STATUS = status
    HEALTH_HTTP_CODE = code

    return jsonify({
        "status": HEALTH_STATUS,
        "code": HEALTH_HTTP_CODE
    })

@app.route("/version")
def version():
    return jsonify({
        "version": VERSION
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
