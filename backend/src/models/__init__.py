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
    code_examples: Optional[List['CodeRepository']] = []
    figures: Optional[List['Figure']] = []
    references: Optional[List['Reference']] = []
    difficulty: DifficultyLevel
    estimated_time: int  # in minutes


class CodeRepository(BaseModel):
    id: str
    title: str
    description: str
    language: str
    framework: str
    files: List[str]
    dependencies: List[str]
    instructions: str
    verification_status: str  # unverified, verified, peerReviewed


class Figure(BaseModel):
    id: str
    title: str
    description: str
    path: str
    figure_type: str  # diagram, screenshot, photo, illustration
    caption: str


class Reference(BaseModel):
    id: str
    title: str
    authors: List[str]
    year: int
    source: str
    url: Optional[str] = None
    citation_type: str  # book, journal, conference, web, paper
    ieee_citation: str


class Module(BaseModel):
    id: str
    title: str
    description: str
    chapters: List[Chapter]
    learning_outcomes: List[str]
    duration: int  # in weeks


class User(BaseModel):
    id: str
    email: str
    role: str  # student, practitioner, enthusiast
    background: str
    preferences: Optional['UserPreferences'] = None
    progress: Optional[List['UserProgress']] = []


class UserPreferences(BaseModel):
    language: str
    theme: str
    difficulty_level: DifficultyLevel
    notification_settings: Optional['NotificationSettings'] = None


class NotificationSettings(BaseModel):
    email_notifications: bool
    chapter_updates: bool
    new_content: bool


class UserProgress(BaseModel):
    chapter_id: str
    completion_percentage: float  # 0-100
    last_accessed: str  # datetime string
    notes: List[str] = []


class RAGChatbot(BaseModel):
    id: str
    knowledge_base: str
    embedding_model: str
    response_model: str
    vector_database: str
    max_context_length: int
    response_time_threshold: float


class HardwareSetupGuide(BaseModel):
    id: str
    title: str
    tier: str  # cloudOnly, budgetKit, premiumKit
    components: List['HardwareComponent']
    instructions: List[str]
    estimated_cost: float
    difficulty: DifficultyLevel
    time_required: int  # in hours


class HardwareComponent(BaseModel):
    name: str
    description: str
    specifications: str
    recommended_vendor: str
    price: float
    alternatives: List['HardwareComponent'] = []


class RAGChatbotModel(BaseModel):
    id: str
    knowledge_base: str
    embedding_model: str
    response_model: str
    vector_database: str
    max_context_length: int
    response_time_threshold: float


class HardwareSetupGuideModel(BaseModel):
    id: str
    title: str
    tier: str  # cloudOnly, budgetKit, premiumKit
    components: List['HardwareComponentModel']
    instructions: List[str]
    estimated_cost: float
    difficulty: DifficultyLevel
    time_required: int  # in hours


class HardwareComponentModel(BaseModel):
    name: str
    description: str
    specifications: str
    recommended_vendor: str
    price: float
    alternatives: List['HardwareComponentModel'] = []


class UserPreferencesModel(BaseModel):
    language: str
    theme: str
    difficulty_level: DifficultyLevel
    notification_settings: Optional['NotificationSettings'] = None


class UserProgressModel(BaseModel):
    chapter_id: str
    completion_percentage: float  # 0-100
    last_accessed: str  # datetime string
    notes: List[str] = []


# Update forward references
Chapter.update_forward_refs()