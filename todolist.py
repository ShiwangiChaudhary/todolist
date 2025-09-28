import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(task):
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    print(f"Added task: {task}")


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet!")
        return
    print("\nYour tasks:")
    for i, t in enumerate(tasks, start=1):
        status = "✓" if t["done"] else "✗"
        print(f"{i}. [{status}] {t['task']}")
    print()


def mark_done(index):
    tasks = load_tasks()
    if 0 < index <= len(tasks):
        tasks[index - 1]["done"] = True
        save_tasks(tasks)
        print(f"Marked task {index} as done!")
    else:
        print("Invalid task number.")


def delete_task(index):
    tasks = load_tasks()
    if 0 < index <= len(tasks):
        removed = tasks.pop(index - 1)
        save_tasks(tasks)
        print(f"Deleted task: {removed['task']}")
    else:
        print("Invalid task number.")


def main():
    print("Welcome to To-Do CLI!")
    print("Commands:")
    print("  add <task>      Add a new task")
    print("  list            List all tasks")
    print("  done <number>   Mark task as done")
    print("  del <number>    Delete a task")
    print("  exit            Quit the program")

    while True:
        command = input("\n> ").strip().split(maxsplit=1)
        if not command:
            continue
        cmd = command[0]

        if cmd == "add" and len(command) > 1:
            add_task(command[1])
        elif cmd == "list":
            list_tasks()
        elif cmd == "done" and len(command) > 1:
            try:
                mark_done(int(command[1]))
            except ValueError:
                print("Please provide a valid task number.")
        elif cmd == "del" and len(command) > 1:
            try:
                delete_task(int(command[1]))
            except ValueError:
                print("Please provide a valid task number.")
        elif cmd == "exit":
            print("Goodbye!")
            break
        else:
            print("Unknown command. Type 'list', 'add <task>', 'done <number>', 'del <number>' or 'exit'.")


if __name__ == "__main__":
    main()
