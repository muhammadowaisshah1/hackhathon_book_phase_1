---
id: 3
title: Tech Textbook Constitution
stage: constitution
date: 2026-01-03
surface: agent
model: gpt-4
feature: none
branch: main
user: user
command: /sp.constitution
labels: [constitution, textbook, ai, robotics, technical]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
tests:
  - none
---

## Prompt

```
/sp.constitution Project: Comprehensive Technical Textbook on Physical AI & Humanoid Robotics

Core principles:
- Technical accuracy through verification of robotics/AI concepts
- Clarity for mixed audience (students with basic AI knowledge learning Physical AI)
- Hands-on practicality (all concepts must connect to ROS 2, Gazebo, NVIDIA Isaac implementations)
- Progressive complexity (beginner-friendly foundations → advanced VLA systems)

Key standards:
- All technical claims verified against official documentation (ROS 2 docs, NVIDIA Isaac docs, Gazebo tutorials)
- Code examples must be tested and functional
- Citation format: IEEE style for technical references
- Source types: Official documentation (60%), peer-reviewed papers (30%), industry blogs/tutorials (10%)
- Technical accuracy check: All commands, APIs, and code snippets validated
- Writing clarity: Flesch-Kincaid grade 11-13 (technical but accessible)

Technology Stack:
- Documentation: Docusaurus
- Development: Claude Code
- Specification: Spec-Kit Plus
- Deployment: GitHub Pages
- RAG Chatbot: OpenAI Agents/ChatKit SDK + FastAPI + Neon Postgres + Qdrant Cloud

Constraints:
- Target length: 200-300 pages (comprehensive textbook)
- Minimum 13 chapters (covering 13-week course structure)
- Format: Docusaurus-compatible Markdown
- Code examples: Python-based, ROS 2 Humble compatible
- Hardware references: Align with document specifications (RTX 4070 Ti+, Jetson Orin Nano, RealSense D435i)

Success criteria:
- All code examples are copy-paste executable
- Clear progression from Module 1 (ROS 2) → Module 4 (VLA)
- Readers can set up development environment and run simulations
- RAG chatbot successfully answers content-specific questions
- Zero deployment errors on GitHub Pages

Educational outcomes alignment:
- Students understand Physical AI principles
- Students can build ROS 2 packages
- Students can simulate robots in Gazebo/Unity
- Students can develop with NVIDIA Isaac platform
- Students can integrate LLMs with robotics
```

## Response snapshot

I have successfully created a comprehensive constitution for the Physical AI & Humanoid Robotics textbook project with the following key elements:

**Version**: 3.0.0 (major update from previous version)

**Core Principles**:
- Technical Accuracy: All robotics/AI concepts verified through official documentation
- Educational Clarity: Content accessible to students with basic AI knowledge
- Hands-on Practicality: All concepts connect to ROS 2, Gazebo, NVIDIA Isaac implementations
- Progressive Complexity: Content follows structured path from beginner to advanced

**Key Sections**:
- Technical Standards: Verification requirements, citation format, content quality
- Technology Stack: Docusaurus, Claude Code, Spec-Kit Plus, GitHub Pages, etc.
- Constraints: 200-300 pages, minimum 13 chapters, Python-based code examples
- Success Criteria: Copy-paste executable code, clear progression, working environment
- Educational Outcomes: Student learning objectives for Physical AI, ROS 2, etc.

I also updated the dependent templates to align with the new constitution:
- plan-template.md: Updated constitution check to reflect new principles
- spec-template.md: Updated constitution compliance section
- tasks-template.md: Updated constitution compliance phase tasks

## Outcome

- ✅ Impact: Created comprehensive technical textbook constitution with detailed requirements
- 🧪 Tests: No tests required for this task
- 📁 Files: Updated constitution.md and 3 template files
- 🔁 Next prompts: Ready for specification work based on new constitution
- 🧠 Reflection: The new constitution properly focuses on technical accuracy and educational outcomes

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Begin specification work with new constitution as guide