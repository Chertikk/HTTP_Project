# HTTP Service API

This is a simple Flask-based REST API for managing a list of items.  
It supports basic operations like viewing, adding, and deleting items, as well as processing input data.

---

## 🚀 How to Run

1. Install dependencies (in virtualenv recommended):

pip install -r requirements.txt

2. Start the server:

python -m app.main

3. Open in browser for Swagger UI:  
[http://127.0.0.1:5000/apidocs](http://127.0.0.1:5000/apidocs) 

---

## 📦 API Endpoints

| Method | Route            | Description              |
|--------|------------------|--------------------------|
| GET    | /items         | Get a list of items      |
| POST   | /items         | Add a new item           |
| DELETE | /items/<name>  | Delete item by name      |
| POST   | /process       | Process input data       |
| GET    | /status        | Check server status      |

---

## 📮 Example curl Requests

### ➕ Add item:
`bash
curl.exe -X POST http://127.0.0.1:5000/items -H "Content-Type: application/json" --data-binary "{\"name\": \"TestItem\", \"value\": 123}"

View items (GET)
curl http://127.0.0.1:5000/items

❌ Delete item (DELETE)
curl -X DELETE http://127.0.0.1:5000/items/TestItem

📈 Visualization

To generate a graph of item count over time, run:

python plot_graph.py

Running Tests
pytest test_app.py