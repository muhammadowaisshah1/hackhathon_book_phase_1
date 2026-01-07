# Tasks: Physical AI & Humanoid Robotics Textbook

**Input**: Design documents from `/specs/002-physical-ai-textbook/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web application with Docusaurus frontend and FastAPI backend**: `docs/`, `backend/src/`, `tests/`

/*
  ============================================================================
  IMPORTANT: The tasks below are generated based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks are organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment
  ============================================================================
*/

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure with docs/ and backend/ directories
- [X] T002 Initialize Docusaurus project in docs/ directory with v3.x
- [X] T003 Initialize FastAPI project in backend/ directory with requirements.txt
- [X] T004 [P] Configure linting and formatting tools for Python and JavaScript
- [X] T005 [P] Set up git repository with proper .gitignore for Python, JS, and documentation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Setup Qdrant vector database configuration and connection framework
- [X] T007 [P] Implement authentication framework using Better-Auth for optional user features
- [X] T008 [P] Setup API routing and middleware structure for FastAPI backend
- [X] T009 Create base data models for Chapter, CodeRepository, and Module entities
- [X] T010 Configure error handling and logging infrastructure for both frontend and backend
- [X] T011 Setup environment configuration management for both frontend and backend
- [X] T012 [P] Create Docker configuration for development and deployment
- [X] T013 Set up content validation scripts for textbook content
- [X] T014 [P] Configure GitHub Actions for CI/CD pipeline

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Student Learning Physical AI Concepts (Priority: P1) 🎯 MVP

**Goal**: Enable students with basic Python and AI knowledge to follow a structured 13-week journey from ROS 2 fundamentals to Vision-Language-Action systems with accessible content and working code examples.

**Independent Test**: Student can navigate through Module 1 (ROS 2 fundamentals) and successfully execute the provided code examples in their local environment.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚟️

- [ ] T015 [P] [US1] Contract test for RAG chatbot query endpoint in tests/contract/test_rag_chatbot.py
- [ ] T016 [P] [US1] Integration test for textbook content navigation in tests/integration/test_content_navigation.py

### Implementation for User Story 1

- [X] T017 [P] [US1] Create Chapter model in backend/src/models/chapter.py
- [X] T018 [P] [US1] Create CodeRepository model in backend/src/models/code_repository.py
- [X] T019 [P] [US1] Create Module model in backend/src/models/module.py
- [X] T020 [P] [US1] Create User model in backend/src/models/user.py
- [X] T021 [US1] Implement ChapterService in backend/src/services/chapter_service.py
- [X] T022 [US1] Implement CodeRepositoryService in backend/src/services/code_repository_service.py
- [X] T023 [US1] Implement ModuleService in backend/src/services/module_service.py
- [X] T024 [US1] Create Part 0 and Part 1 content directories in docs/docs/
- [X] T025 [US1] Create Chapter 0: Introduction to Physical AI & Course Overview in docs/docs/part-0/chapter-0.md
- [X] T026 [US1] Create Chapter 1: ROS 2 Fundamentals in docs/docs/part-1/chapter-1.md
- [X] T027 [US1] Create Chapter 2: ROS 2 Architecture & Communication in docs/docs/part-1/chapter-2.md
- [X] T028 [US1] Create Chapter 3: ROS 2 Packages & Launch Files in docs/docs/part-1/chapter-3.md
- [X] T029 [US1] Create Chapter 4: ROS 2 Navigation & Control in docs/docs/part-1/chapter-4.md
- [X] T030 [US1] Add basic Docusaurus sidebar navigation for Parts 0-1 in docs/sidebars.js
- [X] T031 [US1] Create ROS 2 code examples in docs/docs/part-1/chapter-examples/
- [X] T032 [US1] Implement RAG chatbot query endpoint in backend/src/routers/chat.py
- [X] T033 [US1] Add RAG chatbot component to Docusaurus in docs/src/components/rag-chatbot/
- [X] T034 [US1] Add validation and error handling for content delivery
- [X] T035 [US1] Add logging for user story 1 operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Practitioner Transitioning to Embodied Intelligence (Priority: P2)

**Goal**: Enable practitioners with digital AI experience to access practical examples and working code repositories to apply their existing AI knowledge to robotics applications with an effective RAG chatbot for content search.

**Independent Test**: Practitioner can access the 15+ working code repositories and adapt them for their own robotics projects.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚟️

- [ ] T036 [P] [US2] Contract test for chat history endpoint in tests/contract/test_chat_history.py
- [ ] T037 [P] [US2] Integration test for code repository access in tests/integration/test_code_repositories.py

### Implementation for User Story 2

- [ ] T038 [P] [US2] Create Figure model in backend/src/models/figure.py
- [ ] T039 [P] [US2] Create Reference model in backend/src/models/reference.py
- [ ] T040 [P] [US2] Create RAGChatbot model in backend/src/models/rag_chatbot.py
- [ ] T041 [US2] Implement FigureService in backend/src/services/figure_service.py
- [ ] T042 [US2] Implement ReferenceService in backend/src/services/reference_service.py
- [ ] T043 [US2] Implement RAGChatbotService in backend/src/services/rag_chatbot_service.py
- [ ] T044 [US2] Create Part 2 content directory in docs/docs/
- [ ] T045 [US2] Create Chapter 5: Simulation Environments - Gazebo in docs/docs/part-2/chapter-5.md
- [ ] T046 [US2] Create Chapter 6: Advanced Simulation - NVIDIA Isaac Sim in docs/docs/part-2/chapter-6.md
- [ ] T047 [US2] Create Gazebo and Isaac Sim code examples in docs/docs/part-2/chapter-examples/
- [ ] T048 [US2] Implement chat history endpoint in backend/src/routers/chat.py
- [ ] T049 [US2] Implement chat feedback endpoint in backend/src/routers/chat.py
- [ ] T050 [US2] Add advanced search functionality to RAG chatbot
- [ ] T051 [US2] Create code repository browsing interface in Docusaurus
- [ ] T052 [US2] Integrate with User Story 1 components (content and chatbot)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Robotics Enthusiast Learning AI-Robot Integration (Priority: P3)

**Goal**: Enable robotics enthusiasts to access hardware setup guides and practical examples to build and program robots using current technologies with accessible documentation for different budget tiers.

**Independent Test**: Enthusiast can follow the hardware setup guides for their budget tier and successfully run simulation examples.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚟️

- [ ] T053 [P] [US3] Contract test for hardware setup guide API in tests/contract/test_hardware_guides.py
- [ ] T054 [P] [US3] Integration test for user progress tracking in tests/integration/test_user_progress.py

### Implementation for User Story 3

- [ ] T055 [P] [US3] Create HardwareSetupGuide model in backend/src/models/hardware_setup_guide.py
- [ ] T056 [P] [US3] Create HardwareComponent model in backend/src/models/hardware_component.py
- [ ] T057 [P] [US3] Create UserPreferences model in backend/src/models/user_preferences.py
- [ ] T058 [P] [US3] Create UserProgress model in backend/src/models/user_progress.py
- [ ] T059 [US3] Implement HardwareSetupGuideService in backend/src/services/hardware_setup_guide_service.py
- [ ] T060 [US3] Implement HardwareComponentService in backend/src/services/hardware_component_service.py
- [ ] T061 [US3] Implement UserPreferencesService in backend/src/services/user_preferences_service.py
- [ ] T062 [US3] Implement UserProgressService in backend/src/services/user_progress_service.py
- [ ] T063 [US3] Create Appendix A: Hardware Setup Guides in docs/docs/appendices/hardware-setup-guides.md
- [ ] T064 [US3] Create Appendix B: Software Installation Guide in docs/docs/appendices/software-installation.md
- [ ] T065 [US3] Create Chapter 7: NVIDIA Isaac - Robot Simulation in docs/docs/part-3/chapter-7.md
- [ ] T066 [US3] Create Chapter 8: NVIDIA Isaac - Perception Systems in docs/docs/part-3/chapter-8.md
- [ ] T067 [US3] Create Chapter 9: NVIDIA Isaac - Control Systems in docs/docs/part-3/chapter-9.md
- [ ] T068 [US3] Create Chapter 10: Humanoid Robotics Fundamentals in docs/docs/part-4/chapter-10.md
- [ ] T069 [US3] Create Chapter 11: Humanoid Control & Locomotion in docs/docs/part-4/chapter-11.md
- [ ] T070 [US3] Create Chapter 12: Vision-Language-Action Systems in docs/docs/part-5/chapter-12.md
- [ ] T071 [US3] Create Chapter 13: Capstone - Building Your AI Humanoid in docs/docs/part-5/chapter-13.md
- [ ] T072 [US3] Create Isaac Sim code examples in docs/docs/part-3/chapter-examples/
- [ ] T073 [US3] Create humanoid robotics code examples in docs/docs/part-4/chapter-examples/
- [ ] T074 [US3] Create VLA systems code examples in docs/docs/part-5/chapter-examples/
- [ ] T075 [US3] Implement hardware setup guide API in backend/src/routers/hardware.py
- [ ] T076 [US3] Implement user progress tracking in backend/src/routers/user.py
- [ ] T077 [US3] Add hardware guide interface to Docusaurus
- [ ] T078 [US3] Add user progress tracking to frontend
- [ ] T079 [US3] Integrate with User Story 1 and 2 components

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Constitution Compliance & Quality Assurance

**Purpose**: Ensuring all work meets constitutional requirements

- [ ] T080 [P] Verify all technical claims are verified against official ROS 2, NVIDIA Isaac, and Gazebo documentation (Technical Accuracy)
- [ ] T081 [P] Ensure content is accessible to students with basic AI knowledge (Educational Clarity)
- [ ] T082 [P] Validate all concepts connect to ROS 2, Gazebo, NVIDIA Isaac implementations (Hands-on Practicality)
- [ ] T083 [P] Confirm content follows structured path from beginner to advanced (Progressive Complexity)
- [ ] T084 [P] Verify all code examples are copy-paste executable
- [ ] T085 [P] Check content targets Flesch-Kincaid grade 11-13 (technical but accessible)
- [ ] T086 [P] Ensure all citations follow IEEE format
- [ ] T087 [P] Validate content adheres to 13 core chapters + 3 supplementary chapters requirement
- [ ] T088 [P] Verify code examples are Python 3.10+ and ROS 2 Humble compatible
- [ ] T089 [P] Confirm all simulation examples work in Gazebo Classic/Fortress and NVIDIA Isaac Sim 2023.1+
- [ ] T090 [P] Test RAG chatbot successfully answers 90% of content-specific questions with accurate responses
- [ ] T091 [P] Verify textbook deploys successfully to GitHub Pages without errors

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T092 [P] Documentation updates in docs/
- [ ] T093 Code cleanup and refactoring
- [ ] T094 Performance optimization across all stories
- [ ] T095 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T096 Security hardening
- [ ] T097 Run quickstart.md validation
- [ ] T098 [P] Create custom Docusaurus theme that follows accessibility standards
- [ ] T099 [P] Add translation support for optional Urdu content
- [ ] T100 [P] Implement user authentication via Better-Auth for personalized content
- [ ] T101 [P] Add content adaptation per chapter via button
- [ ] T102 [P] Create 15+ working code repositories in docs/docs/part-*/chapter-examples/
- [ ] T103 [P] Generate vector embeddings of all textbook content in backend/embeddings/
- [ ] T104 [P] Add health check endpoint in backend/src/routers/health.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Constitution Compliance (Phase 6)**: Depends on all desired user stories being complete
- **Polish (Final Phase)**: Depends on all desired user stories and compliance checks being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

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
- Constitution compliance tasks can run in parallel (Phase 6)

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for RAG chatbot query endpoint in tests/contract/test_rag_chatbot.py"
Task: "Integration test for textbook content navigation in tests/integration/test_content_navigation.py"

# Launch all models for User Story 1 together:
Task: "Create Chapter model in backend/src/models/chapter.py"
Task: "Create CodeRepository model in backend/src/models/code_repository.py"
Task: "Create Module model in backend/src/models/module.py"
Task: "Create User model in backend/src/models/user.py"
```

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
5. Each story adds value without breaking previous stories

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
- All work must comply with constitutional requirements before final delivery