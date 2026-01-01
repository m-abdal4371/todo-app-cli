# Tasks: Todo In-Memory Python Console Application

**Input**: Design documents from `specs/001-todo-cli-app/`
**Prerequisites**: plan.md, spec.md, data-model.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the initial project structure and empty files.

- [x] T001 Create the main source directory `src/`
- [x] T002 [P] Create the application entry point file at `src/main.py`
- [x] T003 [P] Create the user interface file at `src/cli.py`
- [x] T004 [P] Create the data model definition file at `src/models.py`
- [x] T005 [P] Create the in-memory database file at `src/repository.py`
- [x] T006 [P] Create the business logic file at `src/services.py`
- [x] T007 [P] Create the Python project configuration file `pyproject.toml`
- [x] T008 [P] Create the main project documentation file `README.md`
- [x] T009 [P] Create the AI assistant usage guide `ai-assistant-guide.md`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Implement the core data structures and repository class that all features depend on.

- [x] T010 Define the `Task` data class in `src/models.py` with fields for id, title, description, and completed status, according to `data-model.md`.
- [x] T011 Implement the `TaskRepository` class structure in `src/repository.py` with an in-memory list to store tasks.
- [x] T012 Implement the main application loop and menu display in `src/main.py`.

**Checkpoint**: Foundation ready. Feature implementation can now begin. (Completed)

---

## Phase 3: Feature 1 - Add Task (FR-1)

**Goal**: Allow a user to add a new task.
**Independent Test**: Run the app, select "Add", enter a title/description, and then view all tasks to see the new task present.

### Implementation for FR-1

- [x] T013 [FR-1] In `src/repository.py`, implement the `add_task` method that appends a new task object to the in-memory list.
- [x] T014 [FR-1] In `src/services.py`, create a `TaskService` class and implement a `create_task` method that takes a title and description, creates a new `Task` object with a unique ID, and passes it to the repository.
- [x] T015 [FR-1] In `src/cli.py`, implement the `prompt_for_new_task` function to get user input for title and description and call the `create_task` service method.
- [x] T016 [FR-1] In `src/main.py`, connect the "Add Task" menu option to the `prompt_for_new_task` CLI function.

---

## Phase 4: Feature 2 - View Tasks (FR-2)

**Goal**: Allow a user to see all existing tasks.
**Independent Test**: Run the app, add one or more tasks, select "View", and verify all tasks are displayed correctly.

### Implementation for FR-2

- [x] T017 [FR-2] In `src/repository.py`, implement the `get_all_tasks` method that returns the complete list of tasks.
- [x] T018 [FR-2] In `src/services.py`, implement a `get_all_tasks` method that calls the repository.
- [x] T019 [FR-2] In `src/cli.py`, implement a `display_all_tasks` function that retrieves tasks from the service and prints them in a human-readable format. Handle the case where no tasks exist.
- [x] T020 [FR-2] In `src/main.py`, connect the "View All Tasks" menu option to the `display_all_tasks` CLI function.

---

## Phase 5: Feature 3 - Update Task (FR-3)

**Goal**: Allow a user to update the title and/or description of a task.
**Independent Test**: Run the app, add a task, select "Update", provide the task's ID and new text, and then view the task to see the changes.

### Implementation for FR-3

- [x] T021 [FR-3] In `src/repository.py`, implement `find_task_by_id` and `update_task` methods.
- [x] T022 [FR-3] In `src/services.py`, implement an `update_task` method that finds a task by ID and updates its title/description.
- [x] T023 [FR-3] In `src/cli.py`, implement `prompt_for_update_task` to get the task ID and new data from the user and call the service.
- [x] T024 [FR-3] In `src/main.py`, connect the "Update Task" menu option to the `prompt_for_update_task` CLI function.

---

## Phase 6: Feature 4 - Delete Task (FR-4)

**Goal**: Allow a user to delete a task.
**Independent Test**: Run the app, add a task, select "Delete", provide the task's ID, and then view tasks to confirm it's gone.

### Implementation for FR-4

- [x] T025 [FR-4] In `src/repository.py`, implement a `delete_task` method that removes a task from the list by ID.
- [x] T026 [FR-4] In `src/services.py`, implement a `delete_task` method.
- [x] T027 [FR-4] In `src/cli.py`, implement `prompt_for_delete_task` and call the service.
- [x] T028 [FR-4] In `src/main.py`, connect the "Delete Task" menu option to the `prompt_for_delete_task` CLI function.

---

## Phase 7: Feature 5 - Toggle Task Status (FR-5)

**Goal**: Allow a user to mark a task as complete or incomplete.
**Independent Test**: Run the app, add a task, select "Toggle Status", provide the task's ID, and then view the task to see the status has changed.

### Implementation for FR-5

- [x] T029 [FR-5] In `src/services.py`, implement a `toggle_task_status` method that uses the existing repository methods to find a task and flip its `completed` boolean.
- [x] T030 [FR-5] In `src/cli.py`, implement `prompt_for_toggle_status` and call the service.
- [x] T031 [FR-5] In `src/main.py`, connect the "Mark Task as Complete/Incomplete" menu option to the `prompt_for_toggle_status` CLI function.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final documentation and code cleanup.

- [x] T032 [P] Review and refine all user-facing messages in `src/cli.py` for clarity and consistency.
- [x] T033 [P] Add comments and docstrings to public functions and classes in all `src/` files.
- [x] T034 [P] Write the final `README.md` with complete setup and usage instructions.
- [x] T035 [P] Write the final `ai-assistant-guide.md` with guidelines for future development.

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** must be completed first.
- **Phase 2 (Foundational)** depends on Phase 1.
- **Phases 3-7 (Features)** all depend on Phase 2. They can be implemented in any order after Phase 2 is complete, but following the numerical order is recommended.
- **Phase 8 (Polish)** should be done last.

The application delivers value after each Feature phase is complete, with the full MVP being ready after Phase 7.
