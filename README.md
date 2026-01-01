# Todo In-Memory Python Console Application

This is a simple command-line Todo application implemented in Python. It allows users to manage todo tasks entirely in memory, supporting basic CRUD (Create, Read, Update, Delete) operations. This project serves as a foundation for demonstrating clean, spec-driven development.

## Features

- Add tasks with a title and description.
- View all tasks with their unique ID, title, description, and completion status.
- Update a task's title and description by its ID.
- Delete a task by its ID.
- Mark a task as complete or incomplete by its ID.

## Getting Started

### Prerequisites

- Python 3.13 or higher.
- `uv` installed. If you don't have `uv`, you can install it using pip:
  ```bash
  pip install uv
  ```

### Setup and Installation

1.  **Initialize the `uv` environment:**
    Open your terminal in the project root and run:
    ```bash
    uv venv
    ```
    This will create a virtual environment in the `.venv` directory.

2.  **Activate the virtual environment:**
    - On Windows (PowerShell):
      ```powershell
      .venv\Scripts\Activate.ps1
      ```
    - On macOS/Linux:
      ```bash
      source .venv/bin/activate
      ```

### Running the Application

Once the environment is activated, you can start the application with the following command:

```bash
uv run python src/main.py
```

The application will start, and you will see the main menu presented in the console.

## Usage

The application is menu-driven. Follow the prompts in the terminal to interact with your todo list.

### Example Workflow:

1.  Start the application.
2.  Select `1` to "Add Task". Enter a title and description.
3.  Select `2` to "View All Tasks" to see the task you just added. Note its ID.
4.  Select `5` to "Mark Task Complete/Incomplete". Enter the ID of the task.
5.  Select `2` again to confirm the status change.
6.  Select `3` to "Update Task". Enter the ID, and then new title/description.
7.  Select `4` to "Delete Task". Enter the ID to remove it.
8.  Select `6` to "Exit" the application.

## Project Structure

```
.
├── src/
│   ├── main.py         # Application entry point and main loop
│   ├── cli.py          # Handles user input/output and menu display
│   ├── models.py       # Defines the Task data structure
│   ├── repository.py   # Manages the in-memory list of tasks
│   └── services.py     # Contains the core business logic for tasks
├── specs/              # Feature specifications, plans, data models, tasks
├── .gitignore          # Git ignore rules
├── pyproject.toml      # Project configuration for uv/Python
├── README.md           # This file
└── ai-assistant-guide.md # Guidelines for AI assistant usage
```
