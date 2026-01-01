from src.services import TaskService
from src.models import Task
from uuid import UUID

def display_menu():
    """Displays the main menu options to the user."""
    print("\n--- ToDo App Menu ---")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print("---------------------")

def get_menu_choice() -> str:
    """Gets the user's menu choice."""
    return input("Enter your choice: ").strip()

def prompt_for_new_task(service: 'TaskService'):
    """Prompts the user for new task details and adds the task."""
    print("\n--- Add New Task ---")
    title = input("Enter task title (required): ").strip()
    description = input("Enter task description (optional): ").strip()

    try:
        task = service.create_task(title, description if description else "")
        print(f"Task '{task.title}' added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def display_all_tasks(service: 'TaskService'):
    """Retrieves and displays all tasks in a human-readable format."""
    print("\n--- All ToDo Tasks ---")
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks found. Add some tasks first!")
        return

    for task in tasks:
        status = "Complete" if task.completed else "Incomplete"
        print(f"ID: {task.id}")
        print(f"  Title: {task.title}")
        print(f"  Description: {task.description if task.description else '(No description)'}")
        print(f"  Status: {status}")
        print("----------------------")

def prompt_for_update_task(service: 'TaskService'):
    """Prompts the user for a task ID and new details to update a task."""
    print("\n--- Update Task ---")
    task_id_str = input("Enter the ID of the task to update: ").strip()
    try:
        task_id = UUID(task_id_str)
    except ValueError:
        print("Error: Invalid UUID format.")
        return

    new_title = input("Enter new title (leave empty to keep current): ").strip()
    new_description = input("Enter new description (leave empty to keep current, type 'CLEAR' to remove): ").strip()

    update_args = {}
    if new_title:
        update_args['title'] = new_title
    if new_description == 'CLEAR':
        update_args['description'] = ''
    elif new_description:
        update_args['description'] = new_description

    if not update_args:
        print("No updates provided.")
        return

    try:
        updated_task = service.update_task(task_id, **update_args)
        if updated_task:
            print(f"Task ID {task_id} updated successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def prompt_for_delete_task(service: 'TaskService'):
    """Prompts the user for a task ID to delete a task."""
    print("\n--- Delete Task ---")
    task_id_str = input("Enter the ID of the task to delete: ").strip()
    try:
        task_id = UUID(task_id_str)
    except ValueError:
        print("Error: Invalid UUID format.")
        return

    try:
        if service.delete_task(task_id):
            print(f"Task with ID {task_id} deleted successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def prompt_for_toggle_status(service: 'TaskService'):
    """Prompts the user for a task ID to toggle its completion status."""
    print("\n--- Toggle Task Status ---")
    task_id_str = input("Enter the ID of the task to toggle status: ").strip()
    try:
        task_id = UUID(task_id_str)
    except ValueError:
        print("Error: Invalid UUID format.")
        return

    try:
        toggled_task = service.toggle_task_status(task_id)
        if toggled_task:
            status = "Complete" if toggled_task.completed else "Incomplete"
            print(f"Task ID {task_id} status toggled to '{status}'.")
        else:
            print(f"Error: Task with ID {task_id} not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
