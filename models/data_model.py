# models/data_model.py

class SampleRequest:
    def __init__(self, name: str, value: int):
        self.name = name
        self.value = value