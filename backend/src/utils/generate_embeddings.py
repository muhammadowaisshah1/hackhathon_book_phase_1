"""
Script to generate vector embeddings of textbook content
This script processes textbook content and generates vector embeddings
that can be stored in the Qdrant vector database for RAG functionality.
"""

import os
import asyncio
from typing import List, Dict, Any
from pathlib import Path

from ..utils.qdrant_service import QdrantService
from ..config import settings


async def process_textbook_content():
    """
    Process textbook content and generate vector embeddings
    """
    print("Starting to process textbook content for vector embeddings...")
    
    # Initialize Qdrant service
    qdrant_service = QdrantService()
    
    # Define the content directory (this would be where textbook content is stored)
    content_dir = Path("docs/docs")
    
    # Process each chapter file
    for part_dir in content_dir.iterdir():
        if part_dir.is_dir() and part_dir.name.startswith("part-"):
            print(f"Processing {part_dir.name}...")
            
            for chapter_file in part_dir.glob("*.md"):
                print(f"  Processing {chapter_file.name}...")
                
                # Read the chapter content
                with open(chapter_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Extract the chapter title from the file content
                title = "Unknown Title"
                lines = content.split('\n')
                for line in lines:
                    if line.startswith('# '):
                        title = line[2:]  # Remove '# ' prefix
                        break
                
                # Create metadata for the content
                metadata = {
                    "part": part_dir.name,
                    "chapter_file": chapter_file.name,
                    "title": title,
                    "source": f"{part_dir.name}/{chapter_file.name}"
                }
                
                # Generate a unique ID for this content
                content_id = f"{part_dir.name}_{chapter_file.stem}"
                
                # Store the content in Qdrant with embeddings
                # In a real implementation, this would generate actual embeddings using OpenAI API
                # For now, we'll use the mock implementation in QdrantService
                await qdrant_service.store_textbook_content(content_id, content, metadata)
    
    print("Completed processing textbook content for vector embeddings.")


def main():
    """
    Main function to run the embedding generation process
    """
    if not settings.openai_api_key:
        print("Warning: OPENAI_API_KEY not set. Embeddings will use mock values.")
    
    # Run the async function
    asyncio.run(process_textbook_content())


if __name__ == "__main__":
    main()