def add_task(tasks, title):
    new_task = {"id": len(tasks) + 1, "title": title, "completed": False}
    tasks.append(new_task)
    return tasks

def toggle_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
    return tasks