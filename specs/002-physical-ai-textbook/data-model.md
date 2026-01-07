# Data Model: Physical AI & Humanoid Robotics Textbook

## Entities

### Chapter
- **Fields**:
  - id: string (unique identifier)
  - title: string (chapter title)
  - content: string (markdown content)
  - part: string (part identifier)
  - number: integer (chapter number)
  - objectives: string[] (learning objectives)
  - prerequisites: string[] (required knowledge)
  - codeExamples: CodeRepository[] (associated code examples)
  - figures: Figure[] (associated figures/diagrams)
  - references: Reference[] (citations)
  - difficulty: enum (beginner, intermediate, advanced)
  - estimatedTime: integer (estimated reading time in minutes)

### CodeRepository
- **Fields**:
  - id: string (unique identifier)
  - title: string (repository title)
  - description: string (brief description)
  - language: string (programming language)
  - framework: string (e.g., ROS 2 Humble)
  - files: File[] (list of files in the repository)
  - dependencies: string[] (required dependencies)
  - instructions: string (setup and execution instructions)
  - verificationStatus: enum (unverified, verified, peerReviewed)

### Figure
- **Fields**:
  - id: string (unique identifier)
  - title: string (figure title)
  - description: string (figure description)
  - path: string (path to image file)
  - type: enum (diagram, screenshot, photo, illustration)
  - caption: string (figure caption)

### Reference
- **Fields**:
  - id: string (unique identifier)
  - title: string (title of the referenced work)
  - authors: string[] (list of authors)
  - year: integer (publication year)
  - source: string (journal, conference, website, etc.)
  - url: string (optional URL)
  - citationType: enum (book, journal, conference, web, paper)
  - ieeeCitation: string (formatted IEEE citation)

### Module
- **Fields**:
  - id: string (unique identifier)
  - title: string (module title)
  - description: string (module description)
  - chapters: Chapter[] (list of chapters in the module)
  - learningOutcomes: string[] (what students will learn)
  - duration: integer (estimated duration in weeks)

### User
- **Fields**:
  - id: string (unique identifier)
  - email: string (user email)
  - role: enum (student, practitioner, enthusiast)
  - background: string (user's technical background)
  - preferences: UserPreferences (user preferences)
  - progress: UserProgress[] (user's progress through chapters)

### UserPreferences
- **Fields**:
  - language: string (preferred language)
  - theme: string (UI theme preference)
  - difficultyLevel: enum (beginner, intermediate, advanced)
  - notificationSettings: NotificationSettings

### NotificationSettings
- **Fields**:
  - emailNotifications: boolean
  - chapterUpdates: boolean
  - newContent: boolean

### UserProgress
- **Fields**:
  - chapterId: string (reference to chapter)
  - completionPercentage: float (0-100)
  - lastAccessed: datetime (timestamp of last access)
  - notes: string[] (user's notes on the chapter)

### RAGChatbot
- **Fields**:
  - id: string (unique identifier)
  - knowledgeBase: string (reference to textbook content)
  - embeddingModel: string (model used for embeddings)
  - responseModel: string (model used for responses)
  - vectorDatabase: string (Qdrant)
  - maxContextLength: integer (maximum context length in tokens)
  - responseTimeThreshold: float (response time threshold in seconds)

### HardwareSetupGuide
- **Fields**:
  - id: string (unique identifier)
  - title: string (guide title)
  - tier: enum (cloudOnly, budgetKit, premiumKit)
  - components: HardwareComponent[] (list of required components)
  - instructions: string[] (step-by-step instructions)
  - estimatedCost: float (estimated cost in USD)
  - difficulty: enum (beginner, intermediate, advanced)
  - timeRequired: integer (time required in hours)

### HardwareComponent
- **Fields**:
  - name: string (component name)
  - description: string (component description)
  - specifications: string (technical specifications)
  - recommendedVendor: string (recommended vendor)
  - price: float (price in USD)
  - alternatives: HardwareComponent[] (alternative components)

## Relationships

- Module contains many Chapters
- Chapter has many CodeRepositories
- Chapter has many Figures
- Chapter has many References
- User has many UserProgress entries
- User has one UserPreferences
- HardwareSetupGuide has many HardwareComponents
- RAGChatbot references textbook content

## Validation Rules

### Chapter
- title must not be empty
- content must be valid markdown
- number must be unique within a module
- difficulty must be one of the defined enum values
- estimatedTime must be positive

### CodeRepository
- title must not be empty
- language must be one of the supported languages
- verificationStatus must be one of the defined enum values
- dependencies must be valid package names

### Reference
- title must not be empty
- year must be a valid year (1900-present)
- citationType must be one of the defined enum values
- ieeeCitation must follow IEEE format

### User
- email must be a valid email address
- role must be one of the defined enum values

### HardwareSetupGuide
- tier must be one of the defined enum values
- estimatedCost must be non-negative
- timeRequired must be positive

## State Transitions

### CodeRepository
- unverified → verified (after testing)
- verified → peerReviewed (after peer review)

### UserProgress
- 0% completion → increasing percentage (as user progresses)
- lastAccessed updates on each access