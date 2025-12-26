# services/storage.py

import json
import os
from datetime import datetime

STORAGE_FILE = "storage.json"

def load_items():
    if os.path.exists(STORAGE_FILE):
        try:
            with open(STORAGE_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_items(items):
    with open(STORAGE_FILE, "w") as f:
        json.dump(items, f, indent=4)

def add_item(item):
    items = load_items()
    item_dict = item.to_dict()
    item_dict["timestamp"] = datetime.now().isoformat()
    items.append(item_dict)
    save_items(items)

def get_all_items():
    return load_items()

def delete_item_by_name(name):
    items = load_items()
    new_items = [item for item in items if item["name"] != name]
    if len(new_items) == len(items):
        return False 
    save_items(new_items)
    return True