# Data Model: Todo Application

**Feature**: Todo In-Memory Python Console Application
**Date**: 2026-01-01

## Summary
This document defines the data structures for the application, based on the `spec.md`.

---

### Entity: `Task`

Represents a single todo item.

#### Fields

| Field         | Type    | Description                                       | Constraints                |
|---------------|---------|---------------------------------------------------|----------------------------|
| `id`          | `UUID`  | A unique identifier for the task.                 | Required, Immutable, System-Generated |
| `title`       | `String`| A short, descriptive title for the task.          | Required, Non-empty        |
| `description` | `String`| A more detailed description of the task.          | Optional                   |
| `completed`   | `Bool`  | The completion status of the task.                | Required, Default: `False` |

#### State Transitions

- A `Task` is created in the `incomplete` (`completed=False`) state.
- The `completed` status can be toggled between `True` and `False` via the "Mark Complete/Incomplete" feature.
- The `title` and `description` can be modified after creation.
- The `id` cannot be changed after creation.

#### Example Object

```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Implement the core feature",
  "description": "Write the code for adding, viewing, and updating tasks.",
  "completed": false
}
```
