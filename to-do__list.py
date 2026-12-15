
# CodeOrbit Python Internship
# Project: To-Do List CLI App

# Empty list to store tasks
tasks = []

# Function to add tasks
def add_task():
    task = input("Enter your task: ")
    tasks.append(task)
    print("Task added successfully!")

# Function to view tasks
def view_tasks():
    if len(tasks) == 0:
        print("Your task list is empty!")
    else:
        print("\nYOUR TO-DO LIST:")
        for i, task in enumerate(tasks, start=1):
            print(i, ".", task)

# Function to delete tasks
def delete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print("Deleted:", removed)
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")

# Main menu
while True:
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        delete_task()

    elif choice == "4":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Try again.")
