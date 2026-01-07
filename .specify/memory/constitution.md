<!--
Sync Impact Report:
- Version change: 2.0.0 → 3.0.0
- Modified principles: All principles redefined for technical textbook focus
- Added sections: Technical Standards, Technology Stack, Constraints, Success Criteria, Educational Outcomes
- Removed sections: Target Outcome, Chapter Quality Rules, Formatting Rules, Content Integrity Rules, Final Deliverable Definition (replaced with more specific sections)
- Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
- Follow-up TODOs: None
-->
# Comprehensive Technical Textbook on Physical AI & Humanoid Robotics Constitution

## Core Principles

### Technical Accuracy
All robotics and AI concepts must be verified through official documentation (ROS 2 docs, NVIDIA Isaac docs, Gazebo tutorials) and peer-reviewed sources. Technical claims must be validated against authoritative references before inclusion. Any disputed technical information must be removed until properly verified.

### Educational Clarity
Content must be accessible to students with basic AI knowledge who are learning Physical AI. Complex concepts should be broken down into digestible parts with clear explanations. All content should target Flesch-Kincaid grade level 11-13 (technical but accessible).

### Hands-on Practicality
All concepts must connect to practical implementations using ROS 2, Gazebo, and NVIDIA Isaac platforms. Every technical chapter must include runnable code examples, simulation scenes, and clear instructions for reproduction. All examples must be tested and verified to work in the specified environment.

### Progressive Complexity
Content must follow a structured learning path from beginner-friendly foundations to advanced VLA (Vision-Language-Action) systems. Each chapter should build upon previous knowledge with clear prerequisites identified. No advanced topic should be introduced before foundational concepts are established.

## Technical Standards

### Verification Requirements
- All technical claims must be verified against official documentation (ROS 2 docs, NVIDIA Isaac docs, Gazebo tutorials)
- Code examples must be tested and functional in specified environments
- Citation format: IEEE style for technical references
- Source distribution: 60% official documentation, 30% peer-reviewed papers, 10% industry blogs/tutorials
- Technical accuracy check: All commands, APIs, and code snippets must be validated

### Content Quality
- Writing clarity: Flesch-Kincaid grade 11-13 (technical but accessible)
- All code examples must be copy-paste executable
- Minimum 13 chapters covering 13-week course structure
- Target length: 200-300 pages (comprehensive textbook)
- Format: Docusaurus-compatible Markdown

## Technology Stack

- Documentation: Docusaurus
- Development: Claude Code
- Specification: Spec-Kit Plus
- Deployment: GitHub Pages
- RAG Chatbot: OpenAI Agents/ChatKit SDK + FastAPI + Neon Postgres + Qdrant Cloud
- Code Examples: Python-based, ROS 2 Humble compatible
- Hardware References: RTX 4070 Ti+, Jetson Orin Nano, RealSense D435i

## Constraints

- Target length: 200-300 pages (comprehensive textbook)
- Minimum 13 chapters (covering 13-week course structure)
- Format: Docusaurus-compatible Markdown
- Code examples: Python-based, ROS 2 Humble compatible
- Hardware references: Align with document specifications (RTX 4070 Ti+, Jetson Orin Nano, RealSense D435i)
- No deployment or DevOps content in core textbook

## Success Criteria

- All code examples are copy-paste executable
- Clear progression from Module 1 (ROS 2) → Module 4 (VLA)
- Readers can set up development environment and run simulations
- RAG chatbot successfully answers content-specific questions
- Zero deployment errors on GitHub Pages
- Content follows structured learning path from basic to advanced concepts
- All technical implementations connect to ROS 2, Gazebo, and NVIDIA Isaac

## Educational Outcomes Alignment

- Students understand Physical AI principles
- Students can build ROS 2 packages
- Students can simulate robots in Gazebo/Unity
- Students can develop with NVIDIA Isaac platform
- Students can integrate LLMs with robotics
- Students can implement VLA systems
- Students can deploy solutions on hardware platforms

## Governance

This constitution supersedes all other practices and guidelines for this textbook project. All content creation and structural decisions must comply with these principles. All pull requests and reviews must verify constitutional compliance. Complexity must be justified with clear educational benefits. Use this constitution as the primary guidance for all development decisions related to the textbook content.

**Version**: 3.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03

<!-- Machine-readable summary -->
```json
{
  "project_name": "Comprehensive Technical Textbook on Physical AI & Humanoid Robotics",
  "principles": [
    "Technical Accuracy",
    "Educational Clarity",
    "Hands-on Practicality",
    "Progressive Complexity"
  ],
  "technical_standards": [
    "Verified against official documentation",
    "IEEE citation format",
    "Flesch-Kincaid grade 11-13",
    "Copy-paste executable code examples"
  ],
  "technology_stack": [
    "Docusaurus",
    "Claude Code",
    "Spec-Kit Plus",
    "GitHub Pages",
    "OpenAI Agents/ChatKit SDK",
    "FastAPI",
    "Neon Postgres",
    "Qdrant Cloud"
  ],
  "constraints": [
    "200-300 pages",
    "Minimum 13 chapters",
    "Python-based code examples",
    "ROS 2 Humble compatible"
  ],
  "success_criteria": [
    "Copy-paste executable code",
    "Clear progression from ROS 2 to VLA",
    "Working development environment",
    "Functional RAG chatbot",
    "Zero deployment errors"
  ],
  "educational_outcomes": [
    "Physical AI principles understanding",
    "ROS 2 package development",
    "Robot simulation in Gazebo/Unity",
    "NVIDIA Isaac platform development",
    "LLM-robotics integration",
    "VLA system implementation"
  ]
}