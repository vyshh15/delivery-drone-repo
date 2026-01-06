import json

TARGET_FILE = "target.json"

def get_target():
    with open(TARGET_FILE, "r") as f:
        data = json.load(f)
    return data["lat"], data["lon"]
