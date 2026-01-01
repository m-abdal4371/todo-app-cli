# AI Assistant Usage Guide

This document provides guidelines for using an AI coding assistant (like Gemini) in the development of this project.

## General Principles

-   **Clarify Intent**: Always provide clear and specific instructions for what you want the AI to do.
-   **Context is Key**: Provide sufficient context, including relevant code snippets, design documents (spec.md, plan.md, data-model.md), and constitutional principles.
-   **Iterative Refinement**: Start with high-level requests and refine them with follow-up prompts.
-   **Verify Output**: Always review AI-generated code for correctness, efficiency, adherence to project standards, and security. Do not commit AI code without review.
-   **Learning Opportunity**: Use AI assistance as a learning tool. Understand the code it generates.

## Project-Specific Guidance

When interacting with the AI assistant for this project:

### Refer to Design Documents

-   **Specification (`specs/001-todo-cli-app/spec.md`)**: For feature requirements, user scenarios, and acceptance criteria.
-   **Implementation Plan (`specs/001-todo-cli-app/plan.md`)**: For architectural decisions, project structure, and technical context.
-   **Data Model (`specs/001-todo-cli-app/data-model.md`)**: For entity definitions and relationships.
-   **Tasks (`specs/001-todo-cli-app/tasks.md`)**: To track progress and ensure all defined tasks are addressed.
-   **Constitution (`.specify/memory/constitution.md`)**: For core principles and constraints that must be upheld.

### Code Style and Standards

-   **Pythonic**: Ensure generated Python code follows PEP 8 guidelines and is idiomatic Python.
-   **Modularity**: Adhere to the layered architecture (CLI, Services, Repository) as defined in `plan.md`.
-   **Error Handling**: Implement explicit error handling with clear messages, as required by the NFRs.
-   **Docstrings/Comments**: All public functions and classes should have clear docstrings.

### Example Prompts

-   "Based on `data-model.md`, create the `Task` dataclass in `src/models.py`. Ensure UUID is used for the ID."
-   "Implement the `create_task` method in `src/services.py` as described in `plan.md` and `spec.md` (FR-1)."
-   "Write the CLI function `display_all_tasks` in `src/cli.py` to list tasks from the service, handling the no-tasks case as per `spec.md` (FR-2)."
