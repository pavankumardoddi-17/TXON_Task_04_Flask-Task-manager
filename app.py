from flask import Flask, render_template, request, redirect, url_for
import json
import os
import uuid

app = Flask(__name__)
DATA_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


@app.route("/")
def index():
    tasks = load_tasks()
    total = len(tasks)
    completed = sum(1 for task in tasks if task.get("completed"))
    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=total - completed
    )


@app.route("/add", methods=["POST"])
def add_task():
    task_name = request.form.get("task", "").strip()
    if task_name:
        tasks = load_tasks()
        tasks.append({
            "id": str(uuid.uuid4()),
            "name": task_name,
            "completed": False
        })
        save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/complete/<task_id>", methods=["POST"])
def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task.get("id") == task_id:
            task["completed"] = not task.get("completed", False)
            break
    save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/delete/<task_id>", methods=["POST"])
def delete_task(task_id):
    tasks = [task for task in load_tasks() if task.get("id") != task_id]
    save_tasks(tasks)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
