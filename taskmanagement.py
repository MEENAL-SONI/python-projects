import sqlite3

# Create a database connection and cursor
conn = sqlite3.connect("task_management.db")
cursor = conn.cursor()

# Create a table to store tasks
cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (
                  id INTEGER PRIMARY KEY,
                  task TEXT NOT NULL,
                  completed INTEGER DEFAULT 0)''')

# Function to add a task
def add_task():
    task = input("Enter a new task: ")
    cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
    conn.commit()
    print("Task added successfully!")

# Get all tasks from the database
def get_tasks():
    cursor.execute("SELECT * FROM tasks")
    return cursor.fetchall()

# Function to view tasks
def view_tasks():
    tasks = get_tasks()
    if not tasks:
        print("No tasks to display.")
    else:
        print("Tasks:")
        for task_id, task_description, completed in tasks:
            status = "Completed" if completed else "Not Completed"
            print(f"{task_id}. {task_description} ({status})")

# Function to mark a task as completed
def mark_completed():
    if not get_tasks():
        print("No tasks to mark as completed.")
        return
    view_tasks()
    try:
        task_id = int(input("Enter the number of the task to mark as completed: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    cursor.execute("SELECT task, completed FROM tasks WHERE id=?", (task_id,))
    row = cursor.fetchone()
    if row is None:
        print("Invalid task number.")
    elif row[1]:
        print("Task is already marked as completed.")
    else:
        cursor.execute("UPDATE tasks SET completed=1 WHERE id=?", (task_id,))
        conn.commit()
        print(f"Task '{row[0]}' marked as completed.")

# Function to remove a task
def remove_task():
    if not get_tasks():
        print("No tasks to remove.")
        return
    view_tasks()
    try:
        task_id = int(input("Enter the number of the task to remove: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    cursor.execute("SELECT task FROM tasks WHERE id=?", (task_id,))
    row = cursor.fetchone()
    if row is None:
        print("Invalid task number.")
    else:
        cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        conn.commit()
        print(f"Task '{row[0]}' removed successfully.")

# Function to save and exit
def save_and_exit():
    conn.close()
    print("Tasks saved. Goodbye!")
    exit()

# Main program loop
while True:
    print("\nTask Management Menu:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Save and Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_completed()
    elif choice == "4":
        remove_task()
    elif choice == "5":
        save_and_exit()
    else:
        print("Invalid choice. Please select a valid option.")