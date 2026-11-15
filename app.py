
from flask import Flask, request, jsonify
from calculator import add, subtract, multiply, divide

app = Flask(__name__)


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Calculator Application is running!",
        "status": "Success",
        "version": "2.0"
    })


# Health check route
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# Calculator API route
@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()

    try:
        a = float(data["a"])
        b = float(data["b"])
        operation = data["operation"]

        operations = {
            "add": add,
            "subtract": subtract,
            "multiply": multiply,
            "divide": divide
        }

        if operation not in operations:
            return jsonify({
                "error": "Invalid operation"
            }), 400

        result = operations[operation](a, b)

        return jsonify({
            "operation": operation,
            "result": result
        })

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "Invalid input"
        }), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
