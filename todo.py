import os

# اسم ملف تخزين المهام
TASKS_FILE = "tasks.txt"

# دالة لإضافة مهمة
def add_task(task_name):
    with open(TASKS_FILE, "a") as f:
        f.write(task_name + "\n")
    print("Task added ")

# دالة لعرض المهام
def list_tasks():
    if not os.path.exists(TASKS_FILE):
        print("No tasks yet")
        return
    with open(TASKS_FILE, "r") as f:
        tasks = f.readlines()
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task.strip()}")

# الدالة الرئيسية للتفاعل مع المستخدم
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

# حلقة مستمرة لتشغيل البرنامج
if __name__ == "__main__":
    while True:
        main()
