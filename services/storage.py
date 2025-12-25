# services/storage.py

# Simple in-memory list to store objects
storage = []

def add_item(item):
    storage.append(item)

def get_all_items():
    return [obj.to_dict() for obj in storage]

def delete_item_by_name(name):
    global storage
    original_len = len(storage)
    storage = [obj for obj in storage if obj.name != name]
    return len(storage) < original_len