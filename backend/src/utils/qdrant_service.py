from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import List, Dict, Any
import logging
from ..config import settings

logger = logging.getLogger(__name__)

class QdrantService:
    def __init__(self):
        # Initialize Qdrant client
        if settings.qdrant_api_key:
            self.client = QdrantClient(
                url=settings.qdrant_host,
                port=settings.qdrant_port,
                api_key=settings.qdrant_api_key,
                https=settings.qdrant_https
            )
        else:
            self.client = QdrantClient(
                host=settings.qdrant_host,
                port=settings.qdrant_port
            )
        
        # Define collection name for textbook content
        self.collection_name = "textbook_content"
        
        # Initialize the collection if it doesn't exist
        self._init_collection()
    
    def _init_collection(self):
        """
        Initialize the Qdrant collection for storing textbook content vectors
        """
        try:
            # Check if collection exists
            collections = self.client.get_collections()
            collection_exists = any(col.name == self.collection_name for col in collections.collections)
            
            if not collection_exists:
                # Create collection with appropriate vector configuration
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(
                        size=1536,  # Default size for OpenAI embeddings
                        distance=models.Distance.COSINE
                    )
                )
                
                logger.info(f"Created Qdrant collection: {self.collection_name}")
            else:
                logger.info(f"Qdrant collection already exists: {self.collection_name}")
        except Exception as e:
            logger.error(f"Error initializing Qdrant collection: {e}")
            raise
    
    async def store_textbook_content(self, content_id: str, content: str, metadata: Dict[str, Any]):
        """
        Store textbook content in Qdrant with vector embeddings
        """
        try:
            # In a real implementation, we would generate embeddings using OpenAI API
            # For now, we'll use a mock embedding
            mock_embedding = [0.0] * 1536  # Placeholder for actual embedding
            
            # Prepare the point to insert
            points = [
                models.PointStruct(
                    id=content_id,
                    vector=mock_embedding,
                    payload={
                        "content": content,
                        "metadata": metadata
                    }
                )
            ]
            
            # Insert the point into the collection
            self.client.upsert(
                collection_name=self.collection_name,
                points=points
            )
            
            logger.info(f"Stored content in Qdrant with ID: {content_id}")
        except Exception as e:
            logger.error(f"Error storing content in Qdrant: {e}")
            raise
    
    async def search_similar_content(self, query_embedding: List[float], limit: int = 10) -> List[Dict[str, Any]]:
        """
        Search for similar content in the Qdrant collection
        """
        try:
            # Perform similarity search
            search_results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=limit
            )
            
            # Extract relevant information from results
            results = []
            for hit in search_results:
                results.append({
                    "id": hit.id,
                    "content": hit.payload.get("content", ""),
                    "metadata": hit.payload.get("metadata", {}),
                    "score": hit.score
                })
            
            logger.info(f"Found {len(results)} similar content items")
            return results
        except Exception as e:
            logger.error(f"Error searching for similar content: {e}")
            raise
    
    async def delete_content(self, content_id: str):
        """
        Delete content from the Qdrant collection
        """
        try:
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.PointIdsList(
                    points=[content_id]
                )
            )
            
            logger.info(f"Deleted content from Qdrant with ID: {content_id}")
        except Exception as e:
            logger.error(f"Error deleting content from Qdrant: {e}")
            raise