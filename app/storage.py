import json
import os
from typing import List, Dict, Optional

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "tasks.json")

def read_tasks() -> List[Dict]:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def write_tasks(tasks: List[Dict]) -> None:
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def get_task(task_id: int) -> Optional[Dict]:
    return next((t for t in read_tasks() if t["id"] == task_id), None)

def next_id(tasks: List[Dict]) -> int:
    return max([t["id"] for t in tasks], default=0) + 1
