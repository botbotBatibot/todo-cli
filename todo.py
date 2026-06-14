import sys

tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet!")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")

def remove_task(index):
    try:
        removed = tasks.pop(index - 1)
        print(f"Removed: {removed}")
    except IndexError:
        print("Invalid task number.")

if __name__ == "__main__":
    while True:
        command = input("\nEnter command (add/show/remove/quit): ").strip().lower()
        if command == "add":
            task = input("Task: ")
            add_task(task)
        elif command == "show":
            show_tasks()
        elif command == "remove":
            show_tasks()
            num = int(input("Task number to remove: "))
            remove_task(num)
        elif command == "quit":
            print("Goodbye!")
            sys.exit()
        else:
            print("Unknown command.")
