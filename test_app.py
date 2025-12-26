import unittest
import json
from app.main import app

class FlaskAppTestCase(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_status_endpoint(self):
        response = self.client.get('/status')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "Server is running"})

    def test_create_and_get_items(self):
        payload = {"name": "TestItem", "value": 123}
        response = self.client.post(
            "/items",
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 201)

        get_response = self.client.get('/items')
        data = get_response.get_json()
        self.assertTrue(any(item["name"] == "TestItem" for item in data["items"]))

    def test_delete_item(self):
        name = "TestItem"
        response = self.client.delete(f"/items/{name}")
        self.assertIn(response.status_code, (200, 404))  # In case it's already deleted