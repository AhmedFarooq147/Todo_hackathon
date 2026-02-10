# Tasks: Phase I – In-Memory Python Console Todo App

**Input**: Design documents from `specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- Paths shown below assume a single project structure: `src/` and `tests/` at the repository root.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [X] T001 Create the project directory structure as defined in `plan.md` (`src`, `tests`).
- [X] T002 Create empty Python files: `src/main.py`, `src/models.py`, `src/services.py`, `src/cli.py`, and `tests/test_services.py`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T003 In `src/models.py`, define the `Todo` data structure (e.g., as a class or a TypedDict).
- [X] T004 In `src/services.py`, initialize the in-memory data store (e.g., `todos = {}`) and the ID counter (`next_id = 1`).
- [X] T005 In `src/main.py`, create the main application loop that will repeatedly call the CLI to show the menu and process user commands.
- [X] T006 In `src/cli.py`, implement the basic menu function that displays options to the user and captures their raw input.

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Manage Todos (Priority: P1) 🎯 MVP

**Goal**: A user can add, view, update, and delete their todo items.

**Independent Test**: Launch the app, add a todo, view the list to confirm it was added, update its text, view it again to confirm the change, and finally delete it.

### Implementation for User Story 1

- [X] T007 [US1] In `src/services.py`, implement the `add_todo(description: str) -> dict` function.
- [X] T008 [US1] In `src/cli.py`, integrate the `add_todo` service function. This involves prompting the user for the description and calling the service.
- [X] T009 [US1] In `src/services.py`, implement the `get_all_todos() -> list[dict]` function.
- [X] T010 [US1] In `src/cli.py`, integrate the `get_all_todos` service function to format and print the list of all todos.
- [X] T011 [US1] In `src/services.py`, implement the `update_todo(todo_id: int, new_description: str) -> dict | None` function.
- [X] T012 [US1] In `src/cli.py`, integrate the `update_todo` service function, prompting for ID and new description.
- [X] T013 [US1] In `src/services.py`, implement the `delete_todo(todo_id: int) -> bool` function.
- [X] T014 [US1] In `src/cli.py`, integrate the `delete_todo` service function.

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently.

---

## Phase 4: User Story 2 - Mark Todos as Complete (Priority: P2)

**Goal**: A user can mark a todo item as complete.

**Independent Test**: Add a todo, view it (confirming its 'pending' status), use the 'complete' function, and view the list again to see the 'complete' status.

### Implementation for User Story 2

- [X] T015 [US2] In `src/services.py`, implement the `mark_todo_complete(todo_id: int) -> dict | None` function.
- [X] T016 [US2] In `src/cli.py`, integrate the `mark_todo_complete` service function, prompting for the ID of the todo to complete.

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories.

- [X] T017 In `src/cli.py`, implement robust input validation for all user inputs (e.g., ensuring menu choices are valid, handling non-integer IDs).
- [X] T018 In `src/services.py`, add error handling for invalid IDs (e.g., raising a custom exception when a `todo_id` is not found). (Handled by returning None from service functions and checking in CLI)
- [X] T019 Review and refactor the entire codebase for clarity, modularity, and adherence to PEP 8 standards.
- [X] T020 Add inline comments and docstrings to explain complex logic and function signatures.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup completion.
- **User Stories (Phase 3 & 4)**: Depend on Foundational phase completion.
- **Polish (Phase 5)**: Depends on all user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2).
- **User Story 2 (P2)**: Can start after Foundational (Phase 2). It is functionally independent of US1 but operates on the same data.

### Within Each User Story

- Service functions should be implemented before being integrated into the CLI.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Manually test all features of User Story 1. The app is now a viable MVP.

### Incremental Delivery

1. After MVP is validated, proceed to Phase 4 (User Story 2).
2. After US2 is implemented, test its functionality.
3. Finally, complete the Polish phase to improve robustness and maintainability.
