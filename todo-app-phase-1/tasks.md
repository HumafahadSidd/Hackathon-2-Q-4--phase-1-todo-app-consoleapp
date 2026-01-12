# Tasks: Evolution of Todo – Phase I: In-Memory Python Console Application

**Input**: Design documents from `/specs/evolution-of-todo-mastering-spec-driven-dev/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Initialize Python project with standard dependencies
- [X] T003 [P] Configure linting and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Setup domain models and entities
- [X] T005 [P] Implement repository interfaces
- [X] T006 [P] Setup application services and validation
- [X] T007 Create base models/entities that all stories depend on
- [X] T008 Configure error handling and validation infrastructure
- [X] T009 Setup environment configuration management

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Basic Task Management (Priority: P1) 🎯 MVP

**Goal**: Implement core task operations (Add, Delete, Update, List, Mark Complete/Incomplete)

**Independent Test**: The application should allow a user to add a task, view it in the list, mark it as complete, and then delete it, all through the console interface.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Contract test for task operations in tests/contract/test_tasks.py
- [X] T011 [P] [US1] Integration test for basic user journey in tests/integration/test_basic_flow.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Create Task model in src/domain/entities/task.py
- [X] T013 [P] [US1] Create TaskList model in src/domain/entities/task_list.py
- [X] T014 [US1] Implement TaskService in src/application/services/task_service.py (depends on T012, T013)
- [X] T015 [US1] Implement basic CRUD operations in src/application/use_cases/
- [X] T016 [US1] Add validation and error handling
- [X] T017 [US1] Add logging for user story 1 operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task Organization (Priority: P2)

**Goal**: Implement priority levels, tags, and due dates for task organization

**Independent Test**: The application should allow a user to create tasks with priority (High/Medium/Low), assign tags, and set due dates, then filter and sort these tasks.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T018 [P] [US2] Contract test for organization features in tests/contract/test_organization.py
- [X] T019 [P] [US2] Integration test for organization user journey in tests/integration/test_organization_flow.py

### Implementation for User Story 2

- [X] T020 [P] [US2] Enhance Task model with priority, tags, due_date in src/domain/entities/task.py
- [X] T021 [US2] Implement organization features in src/application/services/task_service.py
- [X] T022 [US2] Implement organization use cases in src/application/use_cases/
- [X] T023 [US2] Integrate with User Story 1 components

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Task Discovery & Management (Priority: P3)

**Goal**: Implement search, filter, and sort functionality for task discovery

**Independent Test**: The application should allow a user to search for tasks by keyword, filter by various criteria, and sort in different ways.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T024 [P] [US3] Contract test for discovery features in tests/contract/test_discovery.py
- [X] T025 [P] [US3] Integration test for discovery user journey in tests/integration/test_discovery_flow.py

### Implementation for User Story 3

- [X] T026 [P] [US3] Implement search functionality in src/application/services/task_service.py
- [X] T027 [US3] Implement filter and sort functionality in src/application/use_cases/
- [X] T028 [US3] Implement CLI interface for discovery features in src/infrastructure/cli/

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Advanced Task Features (Priority: P4)

**Goal**: Implement due dates and recurring tasks functionality

**Independent Test**: The application should allow a user to set due dates for tasks and configure recurring tasks that appear repeatedly.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T029 [P] [US4] Contract test for advanced features in tests/contract/test_advanced.py
- [X] T030 [P] [US4] Integration test for advanced user journey in tests/integration/test_advanced_flow.py

### Implementation for User Story 4

- [X] T031 [P] [US4] Enhance Task model with recurrence functionality in src/domain/entities/task.py
- [X] T032 [US4] Implement recurring task logic in src/application/services/task_service.py
- [X] T033 [US4] Implement advanced use cases in src/application/use_cases/
- [X] T034 [US4] Update CLI interface for advanced features in src/infrastructure/cli/

**Checkpoint**: All user stories should now be fully functional

---

## Phase 7: Polish & Integration

**Purpose**: Improvements that affect multiple user stories

- [X] T035 [P] Documentation updates in README.md
- [X] T036 Code cleanup and refactoring
- [X] T037 Performance optimization across all stories
- [X] T038 [P] Additional unit tests in tests/unit/
- [X] T039 Security hardening
- [X] T040 Run quickstart validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Builds on all previous stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence