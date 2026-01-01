# Quickstart: Todo In-Memory Python Console Application

**Feature**: Todo In-Memory Python Console Application
**Date**: 2026-01-01

## Overview
This guide provides the essential steps to set up and run the CLI application.

---

### Prerequisites

- Python 3.13 or higher
- `uv` installed. If you don't have `uv`, you can install it using pip:
  ```bash
  pip install uv
  ```

---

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

---

### Running the Application

Once the environment is activated, you can start the application with the following command:

```bash
uv run python src/main.py
```

The application will start, and you will see the main menu presented in the console.

---

### Example Usage

The application will guide you through the available commands. A typical workflow might look like this:

1.  Select "Add Task" from the menu.
2.  Enter a title and description when prompted.
3.  Select "View All Tasks" to see your newly created task with its ID.
4.  Select "Mark Task as Complete" and enter the ID of the task.
5.  Select "View All Tasks" again to see the updated status.
6.  Select "Delete Task" and enter the ID to remove it.
7.  Select "Exit" to close the application.
