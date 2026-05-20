def display_tasks(tasks):
    if not tasks:
        print("\nСписок дел пуст.")
        return
    print("\nВаши задачи:")
    for task in tasks:
        status = "[X]" if task["completed"] else "[ ]"
        print(f"{task['id']}. {status} {task['title']}")

def get_user_input():
    return input("\nВведите команду (add 'название', done 'id', list, exit): ").split(maxsplit=1)
