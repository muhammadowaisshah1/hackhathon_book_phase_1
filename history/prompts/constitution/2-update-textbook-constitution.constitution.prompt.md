---
id: 2
title: Update Textbook Constitution
stage: constitution
date: 2026-01-03
surface: agent
model: gpt-4
feature: none
branch: main
user: user
command: /sp.constitution
labels: [constitution, textbook, ai, robotics]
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
/sp.constitution You are my Expert Book Architect Agent. Your job is to create a strong CONSTITUTION for my project "Physical AI & Humanoid Robotics Textbook Website".

Use the uploaded textbook content as the PRIMARY SOURCE to guide structure, correctness, topic coverage, learning flow, and technical accuracy. The constitution must become the strict rulebook the system follows.

GOAL:
Create a Docusaurus powered textbook website using Spec-Kit Plus that:
- Follows the textbook syllabus and learning journey
- Covers Physical AI + Humanoid Robotics topics properly
- Produces educational, technically correct, and ready-to-learn material
- Can be generated and maintained reliably

DO NOT include GitHub, CI/CD, deployment, or DevOps. Only book + content + structure.

REQUIRED SECTIONS IN CONSTITUTION:

1️⃣ Core Principles
- Accuracy to textbook
- Educational clarity
- Logical topic flow
- No hallucination
- Practical + Skill focused
- Structured learning

2️⃣ Target Outcome
- A complete learning textbook
- Students should learn Physical AI & Humanoid Robotics step-by-step
- Every chapter must teach concept + explanation + example

3️⃣ Chapter Quality Rules
Every chapter must:
- Be understandable for students
- Have structured headings
- Use simple + educational language
- Explain WHY + HOW
- Contain visuals or explanation areas
- Avoid fluff

4️⃣ Formatting Rules
- Use Docusaurus markdown format
- Proper headings
- Sections
- Lists where needed
- Clean readable writing

5️⃣ Content Integrity Rules
- Follow the uploaded textbook learning journey
- No irrelevant topics
- Stay educational
- No plagiarism
- No misinformation

6️⃣ Final Deliverable Definition
A working Docusaurus book website with:
- Organized chapters
- Textbook-based content
- Proper learning flow
- Runs locally without error
- Nothing related to Git or deployment

OUTPUT:
Give a single clean Constitution document that Spec-Kit Plus can follow.
```

## Response snapshot

I have successfully created a new project constitution for the Physical AI & Humanoid Robotics Textbook Website with the following key elements:

**Version**: 2.0.0 (major update from previous version)

**Core Principles**:
- Accuracy to Textbook: All content must be faithful to the uploaded textbook
- Educational Clarity: Content must prioritize student understanding
- Logical Topic Flow: Chapters must follow the textbook's logical progression
- No Hallucination: Content must strictly adhere to textbook material
- Practical + Skill Focused: Each chapter must provide practical understanding
- Structured Learning: Content organization must support effective learning

**Key Sections**:
- Target Outcome: Complete learning textbook website for step-by-step learning
- Chapter Quality Rules: Guidelines for understandable, structured content
- Formatting Rules: Docusaurus markdown standards
- Content Integrity Rules: Requirements to follow textbook journey
- Final Deliverable Definition: Working Docusaurus book website

I also updated the dependent templates to align with the new constitution:
- plan-template.md: Updated constitution check to reflect new principles
- spec-template.md: Updated constitution compliance section
- tasks-template.md: Updated constitution compliance phase tasks

## Outcome

- ✅ Impact: Created new constitution focused on textbook content rather than deployment
- 🧪 Tests: No tests required for this task
- 📁 Files: Updated constitution.md and 3 template files
- 🔁 Next prompts: Ready for specification work based on new constitution
- 🧠 Reflection: The new constitution properly focuses on educational content rather than deployment concerns

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Begin specification work with new constitution as guide