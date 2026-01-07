from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """
    # Database settings
    database_url: str = "postgresql://user:password@localhost/dbname"
    qdrant_host: str = "localhost"
    qdrant_port: int = 6333
    qdrant_collection: str = "textbook_content"
    
    # API settings
    api_key: Optional[str] = None
    openai_api_key: Optional[str] = None
    better_auth_secret: Optional[str] = None
    
    # Application settings
    app_name: str = "Physical AI & Humanoid Robotics Textbook API"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # CORS settings
    frontend_url: str = "http://localhost:3000"
    
    class Config:
        env_file = ".env"

# Create a single instance of settings
settings = Settings()