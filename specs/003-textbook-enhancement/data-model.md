# Data Model: Physical AI & Humanoid Robotics Textbook

## Entity: Chapter
- **Fields**:
  - id: string (unique identifier, e.g., "chapter-2")
  - title: string (chapter title)
  - content: string (Markdown content)
  - wordCount: number (target 2,500-4,000 words)
  - module: string (e.g., "foundations", "ros2", "simulation", etc.)
  - order: number (chapter sequence)
  - status: enum (draft, review, complete)
  - codeExamples: array of CodeExample
  - diagrams: array of Diagram
  - exercises: array of Exercise
  - summary: string (key takeaways)
  - furtherReading: array of string (references)

- **Validation rules**:
  - title must be 5-100 characters
  - content must be 2,500-4,500 words for technical chapters
  - order must be unique within module
  - at least 3 code examples required for technical chapters

- **Relationships**:
  - Contains many CodeExample
  - Contains many Diagram
  - Contains many Exercise
  - Belongs to one Module

## Entity: CodeExample
- **Fields**:
  - id: string (unique identifier)
  - title: string (brief description)
  - language: string (e.g., "python", "bash", "yaml")
  - code: string (the actual code snippet)
  - description: string (explanation of what the code does)
  - chapterId: string (reference to parent chapter)
  - isInteractive: boolean (whether it's embeddable in playground)

- **Validation rules**:
  - code must be syntactically valid for the specified language
  - description must be 10-200 characters
  - chapterId must reference an existing chapter

- **Relationships**:
  - Belongs to one Chapter
  - Belongs to one Module (through Chapter)

## Entity: Diagram
- **Fields**:
  - id: string (unique identifier)
  - title: string (diagram title)
  - description: string (what the diagram illustrates)
  - filePath: string (path to image file)
  - altText: string (accessibility text)
  - chapterId: string (reference to parent chapter)
  - type: enum ("architecture", "workflow", "conceptual", "sequence")

- **Validation rules**:
  - filePath must exist in static assets
  - altText required for accessibility
  - chapterId must reference an existing chapter

- **Relationships**:
  - Belongs to one Chapter
  - Belongs to one Module (through Chapter)

## Entity: Exercise
- **Fields**:
  - id: string (unique identifier)
  - title: string (exercise title)
  - description: string (detailed instructions)
  - difficulty: enum ("beginner", "intermediate", "advanced")
  - expectedOutcome: string (what student should achieve)
  - chapterId: string (reference to parent chapter)
  - solution: string (optional solution or guidance)

- **Validation rules**:
  - description must be 50-500 characters
  - chapterId must reference an existing chapter

- **Relationships**:
  - Belongs to one Chapter
  - Belongs to one Module (through Chapter)

## Entity: UserProgress
- **Fields**:
  - userId: string (anonymous identifier stored in localStorage)
  - chapterId: string (reference to chapter)
  - isCompleted: boolean (whether chapter is marked complete)
  - completionDate: date (when marked complete)
  - bookmarks: array of Bookmark
  - notes: array of Note

- **Validation rules**:
  - userId must be present
  - chapterId must reference an existing chapter
  - completionDate required if isCompleted is true

- **Relationships**:
  - Belongs to one Chapter
  - Contains many Bookmark
  - Contains many Note

## Entity: Bookmark
- **Fields**:
  - id: string (unique identifier)
  - userId: string (anonymous identifier)
  - chapterId: string (reference to chapter)
  - section: string (heading or location in chapter)
  - note: string (optional personal note)
  - createdAt: date (when bookmarked)

- **Validation rules**:
  - userId must be present
  - chapterId must reference an existing chapter

- **Relationships**:
  - Belongs to one UserProgress
  - Belongs to one Chapter

## Entity: Note
- **Fields**:
  - id: string (unique identifier)
  - userId: string (anonymous identifier)
  - chapterId: string (reference to chapter)
  - content: string (the note content)
  - createdAt: date (when created)
  - updatedAt: date (when last modified)

- **Validation rules**:
  - userId must be present
  - chapterId must reference an existing chapter
  - content must be 1-1000 characters

- **Relationships**:
  - Belongs to one UserProgress
  - Belongs to one Chapter

## Entity: Module
- **Fields**:
  - id: string (unique identifier, e.g., "ros2", "simulation")
  - title: string (module title)
  - description: string (overview of module content)
  - order: number (module sequence)
  - chapterIds: array of string (references to chapters in module)

- **Validation rules**:
  - order must be unique
  - chapterIds must reference existing chapters

- **Relationships**:
  - Contains many Chapter