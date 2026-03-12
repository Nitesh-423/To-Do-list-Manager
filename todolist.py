tasks = []
def add_task():
    """Add a new task"""
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added successfully.")

def view_task():
    """View all tasks"""
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\nList of Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def delete_task():
    """Delete a task"""
    if len(tasks) == 0:
        print("No tasks to delete.")
        return
    
    view_task()
    try:
        choice = int(input("Enter task number to delete: "))
        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            print(f"Task '{removed}' deleted successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def update_task():
    """Update/Edit a task"""
    if len(tasks) == 0:
        print("No tasks to update.")
        return
    
    view_task()
    try:
        choice = int(input("Enter task number to update: "))
        if 1 <= choice <= len(tasks):
            new_task = input("Enter new task description: ")
            tasks[choice - 1] = new_task
            print("Task updated successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    """Main program"""
    while True:
        print("\n=== To-Do List Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Update Task")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_task()
            elif choice == 2:
                view_task()
            elif choice == 3:
                delete_task()
            elif choice == 4:
                update_task()
            elif choice == 5:
                print("Thank you for using the To-Do List Application.")
                break
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()