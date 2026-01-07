import os
from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import Optional

class QdrantConfig:
    """
    Configuration class for Qdrant vector database.
    """
    
    def __init__(self):
        self.host = os.getenv("QDRANT_HOST", "localhost")
        self.port = int(os.getenv("QDRANT_PORT", "6333"))
        self.collection_name = os.getenv("QDRANT_COLLECTION", "textbook_content")
        self.vector_size = int(os.getenv("VECTOR_SIZE", "1536"))  # Default for OpenAI embeddings
        
        # Initialize the Qdrant client
        self.client = QdrantClient(
            host=self.host,
            port=self.port
        )
    
    def get_client(self):
        """
        Get the Qdrant client instance.
        """
        return self.client
    
    def create_collection(self):
        """
        Create the collection for storing textbook content vectors.
        """
        # Check if collection already exists
        collections = self.client.get_collections()
        collection_names = [col.name for col in collections.collections]
        
        if self.collection_name not in collection_names:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=self.vector_size,
                    distance=models.Distance.COSINE
                )
            )
            print(f"Created collection: {self.collection_name}")
        else:
            print(f"Collection {self.collection_name} already exists")
    
    def setup_qdrant(self):
        """
        Set up Qdrant with the required configuration.
        """
        self.create_collection()
        print("Qdrant setup completed")