import json
import os

FILE = "task_check.json"

def load_task():
    if not os.path.exists(FILE):
        return[]
    
    with open(FILE, "r",encoding="utf-8") as f:
        data = json.load(f)

def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
        
def show_tasks(tasks):
    with open(FILE, "")
    

