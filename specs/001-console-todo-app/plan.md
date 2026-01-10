# Implementation Plan: Phase I – In-Memory Python Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-01-10 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/001-console-todo-app/spec.md`

**Note**: This template is filled in by the `/sp.plan` command.

## Summary

This plan outlines the technical approach for building a command-line interface (CLI) Todo application in Python, as defined in the Phase I specification. The application will support creating, viewing, updating, deleting, and marking todos as complete. All data will be stored in-memory for a single session. The development will be guided by the project constitution and feature specification, focusing on a modular design and a test-driven approach.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory Python dictionary
**Testing**: Manual CLI testing, with a structure in place for future automated unit tests (`pytest`).
**Target Platform**: Any platform with a standard Python interpreter (Windows, macOS, Linux).
**Project Type**: Single project (console application).
**Performance Goals**: N/A for this phase. Response times should be instant for a human user.
**Constraints**: No external libraries. The application must be self-contained.
**Scale/Scope**: Single-user, single-session. Data is ephemeral.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Adherence to Spec-Kit Plus standards**: **[PASS]** - The specification-driven approach is being followed.
- **Phase I technology constraints (Python, in-memory)**: **[PASS]** - The plan adheres to the Python-only and in-memory storage requirements.
- **Modular and readable code**: **[PENDING]** - The proposed project structure aims to satisfy this, but it will be verified during implementation and code review.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── plan.md              # This file
├── research.md          # Not required for this phase
├── data-model.md        # This will be embedded in the source code
├── quickstart.md        # A simple README.md will serve this purpose
├── contracts/           # N/A for a CLI application
└── tasks.md             # To be created by /sp.tasks
```

### Source Code (repository root)

```text
src/
├── models.py      # Defines the Todo data structure
├── services.py    # Core business logic for managing todos
├── cli.py         # Handles command-line input and output
└── main.py        # Application entry point
tests/
└── test_services.py # Unit tests for the service layer
```

**Structure Decision**: A single project structure is chosen for its simplicity, which is appropriate for a small console application. This structure clearly separates concerns: data (`models.py`), logic (`services.py`), and presentation (`cli.py`), fulfilling the constitutional requirement for modularity.

## Key Design Decisions

Based on the `/sp.plan` request, the following key decisions are documented:

-   **Data Structure**: A **dictionary keyed by ID** is chosen over a list of dictionaries.
    -   **Rationale**: This provides O(1) complexity for lookups, updates, and deletions, which is more efficient than iterating through a list (O(n)). While slightly more complex to manage IDs, the performance benefit is worthwhile.
-   **ID Generation**: A **simple auto-incrementing integer** will be used.
    -   **Rationale**: For a single-session, in-memory application, a global counter is simple, predictable, and sufficient. UUIDs would be overkill.
-   **CLI Flow**: A **menu-driven CLI** will be implemented.
    -   **Rationale**: This is explicitly required by the functional requirements (FR-001) and provides a more guided, user-friendly experience for evaluators compared to command-based input.
-   **Error Handling**: A **defensive validation** style will be used.
    -   **Rationale**: The application will proactively validate user input (e.g., checking if a todo ID exists before attempting to act on it) and provide clear, user-friendly error messages, as outlined in the spec's edge cases.

## Testing Strategy

-   **Manual CLI Testing**: Each menu option (add, view, update, delete, complete, exit) will be manually tested to ensure it functions as expected.
-   **Validation Checks**: The success criteria will be validated directly:
    -   Adding a todo results in it appearing in the view list.
    -   Updating a todo's description is reflected in the next view.
    -   Deleting a todo removes it from the view list.
    -   Marking a todo as complete changes its status in the view list.
    -   Restarting the application confirms that no data has persisted.
-   **Edge Case Testing**:
    -   Attempting actions on an empty todo list.
    -   Entering invalid menu options.
    -   Attempting actions on non-existent todo IDs.

## Development Approach

-   **Incremental Build**: The application will be built incrementally, following a "build-while-testing" approach.
    1.  **Foundation**: Implement the `models.py` data structure and the basic structure of `services.py`.
    2.  **Core Logic**: Implement one service function (e.g., `add_todo`) and its corresponding unit test in `test_services.py` together.
    3.  **CLI Integration**: Wire up the service function to a `cli.py` menu option and perform manual validation.
    4.  Repeat for all core functions (view, update, delete, complete).
-   **Code Quality**: All code will adhere to PEP 8 styling guidelines.

## Complexity Tracking

No violations of the constitution are anticipated. This section is not required.