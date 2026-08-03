from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

FILE = "tasks.json"


# إنشاء ملف JSON إذا لم يكن موجود
if not os.path.exists(FILE):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump([], f)


# قراءة المهام
def load_tasks():
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# حفظ المهام
def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4, ensure_ascii=False)


# الصفحة الرئيسية
@app.route("/")
def home():
    return render_template("index.html")


# جلب جميع المهام
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(load_tasks())


# إضافة مهمة
@app.route("/add", methods=["POST"])
def add_task():

    data = request.get_json()

    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    tasks = load_tasks()

    task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "done": False
    }

    tasks.append(task)

    save_tasks(tasks)

    return jsonify(task), 201


# تغيير حالة المهمة
@app.route("/toggle/<int:id>", methods=["POST"])
def toggle_task(id):

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == id:
            task["done"] = not task["done"]
            save_tasks(tasks)
            return jsonify(task)

    return jsonify({"error": "Task not found"}), 404


# حذف مهمة
@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_task(id):

    tasks = load_tasks()

    new_tasks = [task for task in tasks if task["id"] != id]

    if len(new_tasks) == len(tasks):
        return jsonify({"error": "Task not found"}), 404

    save_tasks(new_tasks)

    return jsonify({"message": "Task deleted"})


if __name__ == "__main__":
    app.run(debug=True)