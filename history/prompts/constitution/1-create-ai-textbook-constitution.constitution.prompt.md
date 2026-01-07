---
id: 1
title: Create AI Textbook Constitution
stage: constitution
date: 2026-01-03
surface: agent
model: gpt-4
feature: none
branch: main
user: user
command: /sp.constitution
labels: [constitution, textbook, ai]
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
/sp.constitution You are my Authoring Agent. Use the uploaded textbook "Hackathon I: Physical AI & Humanoid Robotics Textbook" as the canonical source for facts, structure, and technical requirements. Reference it while generating everything. :contentReference[oaicite:1]{index=1}

Task: Produce the project *Constitution* for an AI-native technical textbook built with Spec-Kit Plus + Docusaurus and deployed to GitHub Pages. The Constitution must be a strict, copy-pasteable policy document the team will follow.

Required sections (clear headings): 
1. Core Principles (short bullets: accuracy, reproducibility, modularity, accessibility, localization, testability).  
2. Citation & Evidence Rules:
   - All factual claims traceable to a primary source (paper, spec, or the uploaded textbook).
   - Citation style: APA (examples for book, web, paper).
   - Code/config examples must include provenance (repo + commit).
3. Content Quality Standards:
   - Minimum peer-reviewed support where applicable (explain when not possible).
   - Flesch-Kincaid target for clarity: grade 10–12.
   - Zero tolerance for plagiarism; enforce automated plagiarism scan on build.
4. Reproducibility & Artifact Requirements:
   - Every chapter with technical content must include: runnable ROS 2 package, URDF example, simulation scene, and a `README.md` with run steps and expected outputs.
   - Provide sample fixtures (dataset, saved weights or small synthetic dataset).
5. Deliverables & Success Criteria:
   - Deployed Docusaurus site on GitHub Pages.
   - Public GitHub repo with tags/releases.
   - Embedded RAG chatbot answering only from selected chapter text, passing accuracy tests (95% on a held-out Q/A set).
   - Demo video ≤90s.
6. Non-negotiable Constraints:
   - Use Spec-Kit Plus to scaffold the Docusaurus site and content generation pipeline.
   - Use FastAPI + OpenAI Agents/ChatKit (or Claude Agents if used in pipeline) for the backend RAG API.
   - Neon Serverless Postgres for user metadata, Qdrant Cloud for vector index.
   - CI: GitHub Actions that build site, run unit tests, run retrieval QA, and deploy to GitHub Pages.
7. Privacy & Auth:
   - Optional: integrate Better-Auth for sign-up and personalization; if used, store only minimal profile fields and explicit consent.
8. Testing & Validation Checks (automatable):
   - Build/Link check, retrieval recall precision, chatbot hallucination tests, sample sim runs (smoke), localization parity (English↔Urdu).

Output format: single Markdown document, ~750–1200 words, with machine-readable JSON block at the end summarizing keys (principles, success_criteria[], constraints[], required_services[]).
```

## Response snapshot

I have successfully created the project constitution for your AI-native technical textbook with the following details:

**New Version**: 1.0.0 (Major version bump from 0.1.0 to 1.0.0 as this is the initial complete constitution)

**Bump Rationale**: This is a major version release as it introduces the complete set of core principles, requirements, and governance structure for the project.

**Files Updated**:
- `.specify/memory/constitution.md` - Main constitution document
- `.specify/templates/plan-template.md` - Added constitution compliance checks
- `.specify/templates/spec-template.md` - Added constitution compliance section
- `.specify/templates/tasks-template.md` - Added constitution compliance phase

**Constitution Highlights**:
- **Core Principles**: Accuracy, Reproducibility, Modularity, Accessibility, Localization, Testability
- **Citation Rules**: All claims must be traceable to primary sources with APA style citations
- **Content Quality**: Flesch-Kincaid grade level 10-12 requirement
- **Reproducibility**: Each technical chapter must include ROS 2 packages, URDF models, and simulation scenes
- **Technology Stack**: Spec-Kit Plus, FastAPI, Neon Postgres, Qdrant Cloud
- **Testing Requirements**: Build/link checks, retrieval tests, hallucination tests, localization parity

**Suggested Commit Message**: `docs: create project constitution v1.0.0 for AI-native textbook`

The constitution is now ready for use and will guide all development decisions for your AI-native technical textbook project. All dependent templates have been updated to align with the new constitutional requirements.

## Outcome

- ✅ Impact: Created complete project constitution with all required sections and updated dependent templates
- 🧪 Tests: No tests required for this task
- 📁 Files: 4 files updated to align with new constitution
- 🔁 Next prompts: Build specification based on updated constitution
- 🧠 Reflection: The constitution provides a solid foundation for the AI-native textbook project with clear principles and requirements

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Implement the first feature specification based on the new constitution