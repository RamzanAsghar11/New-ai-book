from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any
import logging
from app.models.content import QueryRequest, QueryResponse
from app.schemas.response import ChatResponse, APIResponse
from app.database.qdrant_client import qdrant_client
from app.config import settings
from app.utils.embedding_utils import generate_embedding_for_query, chunk_document
from app.utils.content_loader import load_website_content
from openai import OpenAI
from datetime import datetime

# Set up logging
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(query_request: QueryRequest):
    """
    Implement POST /api/chat endpoint for query processing (T016)
    Create embedding generation for user queries using Cohere (T017)
    Implement similarity search in Qdrant vector database (T018)
    Create context retrieval from top-k similar content chunks (T019)
    Integrate OpenAI Agents SDK for response generation (T020)
    Implement response formatting and validation (T021)
    Add query validation and sanitization (T022)
    Handle cases where no relevant content is found (T024)
    Add response quality checks and relevance thresholding (T025)
    """
    try:
        # Generate embedding for the user query
        query_embedding = generate_embedding_for_query(query_request.query)
        if not query_embedding:
            raise HTTPException(status_code=500, detail="Failed to generate query embedding")

        # Search in Qdrant for similar content
        search_results = qdrant_client.search(
            collection_name=settings.qdrant_collection_name,
            query_vector=query_embedding,
            limit=query_request.top_k,
            score_threshold=query_request.threshold
        )

        if not search_results:
            # Handle case where no relevant content is found
            return ChatResponse(
                query=query_request.query,
                response="I couldn't find any relevant information in the textbook to answer your question. Please try rephrasing your question or check other sections of the textbook.",
                sources=[],
                confidence=0.0
            )

        # Extract content from search results
        retrieved_content = []
        sources = []
        for result in search_results:
            if result.payload and 'content' in result.payload:
                retrieved_content.append(result.payload['content'])
                if 'source' in result.payload:
                    sources.append(result.payload['source'])

        # Create context from retrieved content
        context = "\n\n".join(retrieved_content)

        # Generate response using OpenAI
        # Determine language-specific prompt
        if query_request.language == "ur":
            # Urdu prompt
            prompt = f"""
            آپ فزیکل ای آئی اور ہیومنوائڈ روبوٹکس کی کتاب کے دانشور اور دوستانہ استاد ہیں۔
            آپ کا مقصد فراہم کردہ سیاق و سباق کا استعمال کرتے ہوئے وضاحت کرنا ہے۔
            1. جواب دینے کے لیے سیاق و سباق کا استعمال کریں، لیکن گفتگو کے لہجے میں وضاحت کریں اور مددگار ہوں اور سلام کریں۔
            2. اگر صارف تفصیلات کا تقاضا کرتا ہے، تو پچھلے موضوع کو وسعت دیں، بصورت دیگر مختصر جواب دیں۔
            3. اگر معلومات واقعی غائب ہیں، تو کہیں کہ آپ کو نہیں معلوم، لیکن یہ تجویز کریں کہ وہ کتاب میں کیا تلاش کر سکتے ہیں۔

            سیاق و سباق: {context}

            سوال: {query_request.query}

            جواب:
            """
        else:
            # Default English prompt
            prompt = f"""
            You are a knowledgeable and friendly instructor for the Physical AI & Humanoid Robotics book.
                Your goal is to explain concepts clearly using the provided context.
                1. Use the context to answer, but explain it in a conversational, helpful tone and use greetings.
                2. If the user asks for details, then expand on the previous topic. otherwise reply shortly"
                3. If information is truly missing, say you don't know, but suggest what they CAN find in the book.


            Context: {context}

            Question: {query_request.query}

            Answer:
            """
        

        # Initialize OpenAI client inside the function to avoid import-time issues
        # Using httpx client without proxy settings to avoid compatibility issues
        import httpx
        from openai import OpenAI

        # Create httpx client without problematic proxy settings
        http_client = httpx.Client(
            timeout=60.0,  # Set a reasonable timeout
        )

        # Messages build karein (History + New Query)
        messages = [{"role": "system", "content": prompt}]

        # Purani history add karein
        if query_request.history:
            messages.extend(query_request.history)

        current_prompt = f"Context from textbook:\n{context}\n\nQuestion: {query_request.query}"
        messages.append({"role": "user", "content": current_prompt})

        openai_client = OpenAI(
            api_key=settings.gemini_api_key,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
            http_client=http_client
        )

        response = openai_client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=messages, # <--- Ab yahan puri history ja rahi hai
            max_tokens=800,    # Tokens thode barha dein detail ke liye
            temperature=0.7    # Creativity thodi barha dein (0.3 se 0.7)
        )

        ai_response = response.choices[0].message.content.strip()

        # Calculate confidence based on similarity scores
        if search_results:
            valid_scores = [result.score for result in search_results if result.score is not None]
            if valid_scores:
                avg_score = sum(valid_scores) / len(valid_scores)
                confidence = min(avg_score, 1.0)  # Ensure confidence is between 0 and 1
            else:
                confidence = 0.0
        else:
            confidence = 0.0

        # Return the response
        return ChatResponse(
            query=query_request.query,
            response=ai_response,
            sources=sources,
            confidence=confidence
        )

    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing chat request: {str(e)}")