import os

TASKS_FILE = "tasks.txt"

def add_task(task_name):
    with open(TASKS_FILE, "a") as f:
        f.write(task_name + "\n")
    print("Task added ")

def list_tasks():
    if not os.path.exists(TASKS_FILE):
        print("No tasks yet")
        return
    with open(TASKS_FILE, "r") as f:
        tasks = f.readlines()
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task.strip()}")

def main():
    command = input("Write a command (add/list/exit): ").strip()

    if command == "add":
        task_name = input("Enter task name: ").strip()
        add_task(task_name)
    elif command == "list":
        list_tasks()
    elif command == "exit":
        print("Bye  ")
    else:
        print("Unknown command")

if __name__ == "__main__":
    while True:
        main()
