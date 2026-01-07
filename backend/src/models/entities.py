from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class DifficultyLevel(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"

class Chapter(BaseModel):
    id: str
    title: str
    content: str
    part: str
    number: int
    objectives: List[str]
    prerequisites: List[str]
    codeExamples: List['CodeRepository'] = []
    figures: List['Figure'] = []
    references: List['Reference'] = []
    difficulty: DifficultyLevel
    estimatedTime: int

class CodeRepository(BaseModel):
    id: str
    title: str
    description: str
    language: str
    framework: str
    files: List[str]
    dependencies: List[str]
    instructions: str
    verificationStatus: str  # 'unverified', 'verified', 'peerReviewed'

class Figure(BaseModel):
    id: str
    title: str
    description: str
    path: str
    type: str  # 'diagram', 'screenshot', 'photo', 'illustration'
    caption: str

class Reference(BaseModel):
    id: str
    title: str
    authors: List[str]
    year: int
    source: str
    url: Optional[str] = None
    citationType: str  # 'book', 'journal', 'conference', 'web', 'paper'
    ieeeCitation: str

class Module(BaseModel):
    id: str
    title: str
    description: str
    chapters: List[Chapter] = []
    learningOutcomes: List[str]
    duration: int  # estimated duration in weeks

class User(BaseModel):
    id: str
    email: str
    role: str  # 'student', 'practitioner', 'enthusiast'
    background: str
    preferences: Optional['UserPreferences'] = None
    progress: List['UserProgress'] = []

class UserPreferences(BaseModel):
    language: str
    theme: str
    difficultyLevel: DifficultyLevel
    notificationSettings: Optional['NotificationSettings'] = None

class NotificationSettings(BaseModel):
    emailNotifications: bool
    chapterUpdates: bool
    newContent: bool

class UserProgress(BaseModel):
    chapterId: str
    completionPercentage: float  # 0-100
    lastAccessed: str  # datetime as string
    notes: List[str] = []

class RAGChatbot(BaseModel):
    id: str
    knowledgeBase: str
    embeddingModel: str
    responseModel: str
    vectorDatabase: str
    maxContextLength: int
    responseTimeThreshold: float

class HardwareSetupGuide(BaseModel):
    id: str
    title: str
    tier: str  # 'cloudOnly', 'budgetKit', 'premiumKit'
    components: List['HardwareComponent'] = []
    instructions: List[str]
    estimatedCost: float
    difficulty: DifficultyLevel
    timeRequired: int  # time required in hours

class HardwareComponent(BaseModel):
    name: str
    description: str
    specifications: str
    recommendedVendor: str
    price: float
    alternatives: List['HardwareComponent'] = []

# Update forward references
Chapter.update_forward_refs()