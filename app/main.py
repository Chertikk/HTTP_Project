from flask import Flask, request, jsonify
from services.validation import validate_input
from models.data_model import SampleRequest
from services.storage import add_item, get_all_items, delete_item_by_name

# Create Flask application
app = Flask(__name__)  # Fixed: was 'name', should be 'name'

# Endpoint to process POST request with JSON data
@app.route("/process", methods=["POST"])
def process():
    data = request.get_json()

    # Validate the incoming JSON payload
    if not validate_input(data):
        return jsonify({"error": "Invalid input"}), 400

    # Map JSON to model object
    model = SampleRequest(**data)

    # Prepare and return response
    result = {
        "message": f"Received {model.name} with value {model.value}"
    }
    return jsonify(result), 200

# Status check endpoint
@app.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "Server is running"}), 200

# GET endpoint with query parameter (e.g., /items?count=5)
@app.route("/items", methods=["GET"])
def get_items():
    # Optional: handle count parameter
    count = request.args.get("count", type=int)

    # Get all items from storage
    items = get_all_items()

    # Slice if count specified
    if count is not None:
        items = items[:count]

    return jsonify({"items": items}), 200

# POST endpoint to add item to storage
@app.route("/items", methods=["POST"])
def create_item():
    data = request.get_json()

    # Validate input
    if not validate_input(data):
        return jsonify({"error": "Invalid input"}), 400

    item = SampleRequest(**data)
    add_item(item)
    return jsonify({"message": "Item added successfully"}), 201

# DELETE endpoint to remove item by name
@app.route("/items/<name>", methods=["DELETE"])
def delete_item(name):
    success = delete_item_by_name(name)
    if success:
        return jsonify({"message": f"Item '{name}' deleted"}), 200
    else:
        return jsonify({"error": f"Item '{name}' not found"}), 404

# Run the Flask development server
if __name__ == "__main__":
    app.run(debug=True)