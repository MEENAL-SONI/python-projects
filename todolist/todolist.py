import os

# Global variables
tasks = []

# Function to add a task with a priority
def add_task():
    task = input("Enter task description: ")
    priority = input("Enter priority level (low, medium, high): ")
    tasks.append((task, priority))
    print("Task added successfully!")

# Function to mark a task as completed
def complete_task():
    if tasks:
        print("Tasks:")
        for i, (task, priority) in enumerate(tasks):
            print(f"{i + 1}. Task: {task}, Priority: {priority}")

        choice = int(input("Enter the task number to mark as completed: "))
        if 1 <= choice <= len(tasks):
            completed_task = tasks.pop(choice - 1)
            print(f"Task '{completed_task[0]}' marked as completed.")
        else:
            print("Invalid task number.")
    else:
        print("No tasks to mark as completed.")

# Function to display tasks by priority
def display_tasks():
    if tasks:
        sorted_tasks = sorted(tasks, key=lambda x: (x[1], x[0]))
        print("Tasks:")
        for i, (task, priority) in enumerate(sorted_tasks):
            print(f"{i + 1}. Task: {task}, Priority: {priority}")
    else:
        print("No tasks to display.")

# Function to save tasks to a file
def save_tasks():
    with open("tasks.txt", "w") as file:
        for task, priority in tasks:
            file.write(f"{task},{priority}\n")
    print("To-Do List saved successfully. Exiting...")

# Function to load tasks from a file
def load_tasks():
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as file:
            for line in file:
                task, priority = line.strip().split(',')
                tasks.append((task, priority))
        print("To-Do List loaded successfully.")
    else:
        print("No saved tasks found.")

# Main program loop
if __name__ == "__main__":
    load_tasks()
    while True:
        print("\nWelcome to the To-Do List Application!")
        print("1. Add a task")
        print("2. Mark a task as completed")
        print("3. Display tasks")
        print("4. Save and Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            complete_task()
        elif choice == '3':
            display_tasks()
        elif choice == '4':
            save_tasks()
            break
        else:
            print("Invalid choice. Please try again.")
