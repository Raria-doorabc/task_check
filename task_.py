import json
import os

FILE = "task_check.json"

def load_task():
    if not os.path.exists(FILE):
        return[]
    
    with open(FILE, "r",encoding="utf-8") as f:
        data = json.load(f)
    
