# services/validation.py

def validate_input(data):
    if not isinstance(data, dict):
        return False
    if "name" not in data or "value" not in data:
        return False
    if not isinstance(data["name"], str):
        return False
    if not isinstance(data["value"], int):
        return False
    return True