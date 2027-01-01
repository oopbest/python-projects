import json
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if TASKS_FILE.exists():
        try:
            return json.loads(TASKS_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []
    return []


def save_tasks(tasks):
    TASKS_FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def show_menu():
    print("\n📋 Task Manager")
    print(
        """1. Add Task
2. View Tasks
3. Complete Task
4. Delete Task
0. Exit"""
    )


def view_tasks(tasks):
    if not tasks:
        print("\n📭 No tasks yet.")
        return

    print("\n📝 Your Tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "✅" if task["completed"] else "⬜"
        print(f"  {index}. [{status}] {task['title']}")


def get_task_index(tasks, action):
    view_tasks(tasks)
    if not tasks:
        return None

    raw = input(f"\nEnter task number to {action}: ").strip()
    try:
        num = int(raw)
        if 1 <= num <= len(tasks):
            return num - 1
        print(f"⚠️ Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("⚠️ Please enter a valid number.")
    return None


def add_task(tasks):
    title = input("\nEnter task title: ").strip()
    if not title:
        print("⚠️ Task title cannot be empty.")
        return

    tasks.append({"title": title, "completed": False})
    save_tasks(tasks)
    print(f"✅ Added: {title}")


def complete_task(tasks):
    index = get_task_index(tasks, "complete")
    if index is None:
        return

    if tasks[index]["completed"]:
        print(f"ℹ️ Task '{tasks[index]['title']}' is already completed.")
        return

    tasks[index]["completed"] = True
    save_tasks(tasks)
    print(f"🎉 Completed: {tasks[index]['title']}")


def delete_task(tasks):
    index = get_task_index(tasks, "delete")
    if index is None:
        return

    removed = tasks.pop(index)
    save_tasks(tasks)
    print(f"🗑️ Deleted: {removed['title']}")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("\nPlease select an option: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "0":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid option. Please choose 0-4.")


if __name__ == "__main__":
    main()
