from src.cli import display_menu, get_menu_choice, prompt_for_new_task, display_all_tasks, prompt_for_update_task, prompt_for_delete_task, prompt_for_toggle_status
from src.services import TaskService
from src.repository import TaskRepository

def main():
    """Main function to run the ToDo CLI application."""
    repository = TaskRepository()
    service = TaskService(repository)

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == '1':
            prompt_for_new_task(service)
        elif choice == '2':
            display_all_tasks(service)
        elif choice == '3':
            prompt_for_update_task(service)
        elif choice == '4':
            prompt_for_delete_task(service)
        elif choice == '5':
            prompt_for_toggle_status(service)
        elif choice == '6':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
