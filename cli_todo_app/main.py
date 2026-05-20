from src.storage import load_tasks, save_tasks
from src.logic import add_task, toggle_task
from src.interface import display_tasks, get_user_input

def main():
    tasks = load_tasks()
    while True:
        display_tasks(tasks)
        user_choice = get_user_input()
        
        if not user_choice: continue
        cmd = user_choice[0].lower()

        if cmd == "exit":
            save_tasks(tasks)
            break
        elif cmd == "add" and len(user_choice) > 1:
            tasks = add_task(tasks, user_choice[1])
        elif cmd == "done" and len(user_choice) > 1:
            try:
                tasks = toggle_task(tasks, int(user_choice[1]))
            except ValueError:
                print("Ошибка: ID должен быть числом")
        elif cmd == "list":
            continue
        save_tasks(tasks)

if __name__ == "__main__":
    main()