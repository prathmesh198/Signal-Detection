import json
from datetime import datetime

def save_signal(signal, filename="output/signals.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(signal)

    with open(filename, "w") as f:
        json.dump(data, f, indent=2)