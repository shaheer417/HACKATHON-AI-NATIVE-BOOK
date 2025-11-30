"""
RAG Pipeline Service
Retrieval-Augmented Generation for answering questions
"""

from typing import List, Dict
from openai import OpenAI
from app.core.config import settings
from app.services.qdrant_client import get_qdrant_client
from app.services.embedding import embedding_service


class RAGPipeline:
    """RAG pipeline for question answering"""
    
    def __init__(self):
        """Initialize RAG pipeline"""
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.qdrant = get_qdrant_client()
        self.collection_name = "ai_book_content"
        self.model = "gpt-3.5-turbo"
    
    def retrieve_context(self, query: str, top_k: int = 3) -> List[Dict]:
        """
        Retrieve relevant context from vector database
        
        Args:
            query: User question
            top_k: Number of results to retrieve
            
        Returns:
            List of relevant text chunks with metadata
        """
        try:
            # Generate query embedding
            query_embedding = embedding_service.generate_embedding(query)
            
            # Search in Qdrant
            search_results = self.qdrant.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=top_k
            )
            
            # Extract context
            contexts = []
            for result in search_results:
                contexts.append({
                    'text': result.payload.get('text', ''),
                    'metadata': result.payload.get('metadata', {}),
                    'score': result.score
                })
            
            return contexts
        except Exception as e:
            print(f"Error retrieving context: {e}")
            return []
    
    def generate_response(
        self, 
        query: str, 
        contexts: List[Dict],
        chat_history: List[Dict] = None
    ) -> str:
        """
        Generate response using retrieved context
        
        Args:
            query: User question
            contexts: Retrieved context chunks
            chat_history: Previous conversation history
            
        Returns:
            Generated response
        """
        # Build context string
        context_str = "\n\n".join([
            f"[Source: {ctx['metadata'].get('header', 'Unknown')}]\n{ctx['text']}"
            for ctx in contexts
        ])
        
        # Build system prompt
        system_prompt = f"""You are an expert AI assistant for a book about Physical AI and Humanoid Robotics. 
Your role is to answer questions based on the book content provided.

Guidelines:
- Answer questions accurately based on the provided context
- If the context doesn't contain enough information, say so
- Be concise but informative
- Use examples from the book when relevant
- Mention specific robots (Tesla Optimus, Boston Dynamics Atlas, etc.) when appropriate

Context from the book:
{context_str}
"""
        
        # Build messages
        messages = [{"role": "system", "content": system_prompt}]
        
        # Add chat history if provided
        if chat_history:
            for msg in chat_history[-5:]:  # Last 5 messages
                messages.append({
                    "role": msg.get("role", "user"),
                    "content": msg.get("content", "")
                })
        
        # Add current query
        messages.append({"role": "user", "content": query})
        
        try:
            # Generate response
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error generating response: {e}")
            return "I apologize, but I encountered an error generating a response. Please try again."
    
    def answer_question(
        self, 
        query: str, 
        chat_history: List[Dict] = None
    ) -> Dict:
        """
        Complete RAG pipeline: retrieve + generate
        
        Args:
            query: User question
            chat_history: Previous conversation
            
        Returns:
            Dict with response and sources
        """
        # Retrieve relevant context
        contexts = self.retrieve_context(query, top_k=3)
        
        # Generate response
        response = self.generate_response(query, contexts, chat_history)
        
        # Return response with sources
        return {
            'response': response,
            'sources': [
                {
                    'header': ctx['metadata'].get('header', 'Unknown'),
                    'score': ctx['score']
                }
                for ctx in contexts
            ]
        }


# Create singleton instance
rag_pipeline = RAGPipeline()