from flask import Flask, request, jsonify
from services.validation import validate_input
from models.data_model import SampleRequest
from services.storage import add_item, get_all_items, delete_item_by_name
import logging
from flasgger import Swagger, swag_from

# Configure logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

# Create Flask application
app = Flask(__name__)
swagger = Swagger(app)

# Home route for base URL with HTML message
@app.route("/", methods=["GET"])
def home():
    return """
    <h2>Welcome to the HTTP Service!</h2>
    <p>Use <a href='/items'>/items</a> to view stored items.</p>
    <p>Use <a href='/status'>/status</a> to check server status.</p>
    <p>Send POST to <code>/items</code> or <code>/process</code> using curl or Postman.</p>
    """

# Endpoint to process POST request with JSON data
@app.route("/process", methods=["POST"])
@swag_from({
    'summary': 'Process input data',
    'consumes': ['application/json'],
    'parameters': [
        {
            'in': 'body',
            'name': 'body',
            'required': True,
            'schema': {
                'example': {
                    'name': 'TestItem',
                    'value': 123
                }
            }
        }
    ],
    'responses': {
        200: {
            'description': 'Success',
            'examples': {
                'application/json': {
                    'message': 'Received TestItem with value 123'
                }
            }
        },
        400: {
            'description': 'Invalid input'
        }
    }
})
def process():
    data = request.get_json()
    logging.info("POST /process - Received data: %s", data)

    if not validate_input(data):
        logging.warning("POST /process - Validation failed")
        return jsonify({"error": "Invalid input"}), 400

    model = SampleRequest(**data)
    result = {
        "message": f"Received {model.name} with value {model.value}"
    }

    logging.info("POST /process - Processed data successfully")
    return jsonify(result), 200

# Status check endpoint
@app.route("/status", methods=["GET"])
@swag_from({
    'summary': 'Check server status',
    'responses': {
        200: {
            'description': 'Server is running',
            'examples': {
                'application/json': {
                    'status': 'Server is running'
                }
            }
        }
    }
})
def status():
    logging.info("GET /status - Server status checked")
    return jsonify({"status": "Server is running"}), 200

# GET endpoint with query parameter
@app.route("/items", methods=["GET"])
@swag_from({
    'summary': 'Get a list of items',
    'parameters': [
        {
            'name': 'count',
            'in': 'query',
            'type': 'integer',
            'required': False,
            'description': 'Number of items to return'
        }
    ],
    'responses': {
        200: {
            'description': 'List of items',
            'examples': {
                'application/json': {
                    'items': [
                        {
                            'name': 'TestItem',
                            'value': 123,
                            'timestamp': '2025-12-26T14:31:02'
                        }
                    ]
                }
            }
        }
    }
})
def get_items():
    count = request.args.get("count", type=int)
    logging.info("GET /items - Query parameter count=%s", count)

    items = get_all_items()
    if count is not None:
        items = items[:count]

    logging.info("GET /items - Returned %d items", len(items))
    return jsonify({"items": items}), 200

# POST endpoint to add item
@app.route("/items", methods=["POST"])
@swag_from({
    'summary': 'Add a new item',
    'consumes': ['application/json'],
    'parameters': [
        {
            'in': 'body',
            'name': 'body',
            'required': True,
            'schema': {
                'example': {
                    'name': 'NewItem',
                    'value': 456
                }
            }
        }
    ],
    'responses': {
        201: {
            'description': 'Item added successfully',
            'examples': {
                'application/json': {
                    'message': 'Item added successfully'
                }
            }
        },
        400: {
            'description': 'Invalid input'
        }
    }
})
def create_item():
    data = request.get_json()
    logging.info("POST /items - Received data: %s", data)

    if not validate_input(data):
        logging.warning("POST /items - Validation failed")
        return jsonify({"error": "Invalid input"}), 400

    item = SampleRequest(**data)
    add_item(item)
    logging.info("POST /items - Item '%s' added", item.name)
    return jsonify({"message": "Item added successfully"}), 201

# DELETE endpoint
@app.route("/items/<name>", methods=["DELETE"])
@swag_from({
    'summary': 'Delete an item by name',
    'parameters': [
        {
            'name': 'name',
            'in': 'path',
            'type': 'string',
            'required': True,
            'description': 'Name of the item to delete'
        }
    ],
    'responses': {
        200: {
            'description': 'Item deleted',
            'examples': {
                'application/json': {
                    'message': "Item 'ItemName' deleted"
                }
            }
        },
        404: {
            'description': 'Item not found'
        }
    }
})
def delete_item(name):
    logging.info("DELETE /items/%s - Attempting to delete", name)
    success = delete_item_by_name(name)

    if success:
        logging.info("DELETE /items/%s - Deleted successfully", name)
        return jsonify({"message": f"Item '{name}' deleted"}), 200
    else:
        logging.warning("DELETE /items/%s - Item not found", name)
        return jsonify({"error": f"Item '{name}' not found"}), 404

# Run the Flask development server
if __name__ == "__main__":
    logging.info("Starting Flask server")
    app.run(debug=True)