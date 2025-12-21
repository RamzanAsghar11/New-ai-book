# RAG Chatbot Feature Specification

## Feature Overview

### Purpose
Implement a Retrieval-Augmented Generation (RAG) chatbot that allows users to ask questions about the PhysicalAI & Humanoid Robotics textbook content. The chatbot will provide accurate, contextually relevant answers by retrieving information from the website's content and generating responses using AI.

### Scope
- Backend API service using FastAPI to handle chat queries
- Qdrant vector database for content indexing and retrieval
- Cohere embedding model for content vectorization
- OpenAI Agents SDK for response generation
- Frontend ChatKit widget positioned on the bottom-right of all pages
- Integration with existing Docusaurus website structure
- Environment configuration via .env file

### Benefits
- Enhanced user experience by providing instant access to textbook information
- Reduced time for users to find specific content within the course
- Improved learning experience through interactive Q&A functionality
- Scalable solution that grows with course content

## Functional Requirements

### Backend APIs and Endpoints
- **Chat endpoint**: POST `/api/chat` to submit user queries and receive AI responses
- **Health endpoint**: GET `/health` to check backend service status
- **Indexing endpoint**: POST `/api/index` to trigger content indexing (admin only)
- **Status endpoint**: GET `/api/status` to check indexing status and available content

### Vector Database Behavior
- Content from website is indexed into Qdrant vector database using Cohere embeddings
- Vector database maintains persistent storage of document embeddings
- Indexing process is deterministic and reproducible
- Database collection name is configurable via environment variables
- Supports similarity search with configurable threshold for relevance

### Embedding and Retrieval Logic
- Content from website is processed and converted to embeddings using Cohere model
- When a query is received, it's converted to an embedding and compared against stored embeddings
- Top-k most relevant content chunks are retrieved based on similarity scores
- Retrieved content is used as context for response generation
- Minimum relevance threshold ensures quality of retrieved results

### OpenAI Agents Response Logic
- Uses retrieved context to generate accurate responses to user queries
- Responses are grounded in the website content to prevent hallucinations
- Response generation follows educational tone appropriate for textbook
- Handles cases where no relevant content is found by informing the user appropriately

### Error Handling and Fallbacks
- Graceful handling of backend service unavailability
- Clear error messages when content cannot be found
- Fallback responses when AI service is unavailable
- Proper error logging for debugging and monitoring
- Frontend shows user-friendly messages during backend failures

## Frontend Requirements

### Chat Widget Behavior
- Floating chat widget appears on all website pages
- Widget expands to show full chat interface when clicked
- Previous conversation history persists during the session
- Clear visual indicators for loading and processing states
- Ability to minimize/maximize the chat window

### Placement, Theme, and Responsiveness
- Positioned in bottom-right corner of all pages
- Theme adapts to website's light/dark mode preferences
- Responsive design works on mobile, tablet, and desktop
- Consistent styling with website's color scheme and typography
- Non-intrusive design that doesn't interfere with main content

### Lazy Loading and Non-Blocking Behavior
- Chat widget loads asynchronously without blocking page rendering
- JavaScript bundle is loaded only when widget is needed
- No impact on website's core functionality if chat service is down
- Performance-safe implementation that doesn't affect page speed

## Data & Knowledge Constraints

### Only Website Content is Indexed
- Chatbot knowledge is limited exclusively to website content
- No external information sources are used
- Content is extracted from Docusaurus documentation files
- Indexing process is automated and runs on content updates
- All content comes from the PhysicalAI & Humanoid Robotics textbook

### Deterministic Ingestion and Retrieval
- Content ingestion process is repeatable and consistent
- Same input content produces identical indexing results
- Retrieval algorithm produces consistent results for identical queries
- Version control for indexed content to track changes over time

### Explicit Handling When No Answer is Found
- Chatbot clearly indicates when requested information is not available
- Provides helpful suggestions when exact answer cannot be found
- Directs users to relevant sections of the website when possible
- Maintains professional and educational tone in all responses

## Configuration

### All Environment Variables (.env)
- `QDRANT_URL`: URL for Qdrant vector database
- `QDRANT_API_KEY`: API key for Qdrant authentication (if required)
- `COHERE_API_KEY`: API key for Cohere embedding service
- `OPENAI_API_KEY`: API key for OpenAI Agents service
- `QDRANT_COLLECTION_NAME`: Name of the collection in Qdrant
- `BACKEND_PORT`: Port number for FastAPI backend (default: 8000)
- `BACKEND_HOST`: Host for FastAPI backend (default: localhost)

### Ports, URLs, API Keys, Collection Names
- Backend service runs on configurable port (default: 8000)
- Frontend communicates with backend via HTTP API
- All sensitive configuration stored in environment variables
- Default values provided for local development
- Production configuration via environment variables

## Quality & Reliability

### Zero Runtime Errors
- All API endpoints include proper error handling
- Input validation prevents invalid requests from causing failures
- Graceful degradation when external services are unavailable
- Comprehensive error logging for debugging

### Typed APIs
- Backend API endpoints have proper request/response validation
- Type hints for all API parameters and return values
- Automatic API documentation generation
- Request/response schemas defined and validated

### Graceful Handling of Backend Downtime
- Frontend continues to function when chatbot backend is down
- Clear user notifications when service is unavailable
- No impact on core website functionality
- Automatic reconnection attempts when service becomes available

## Security & Privacy

### No Secrets in Code
- All API keys and sensitive information stored in environment variables
- .env file is git-ignored and not committed to repository
- Configuration validation prevents accidental exposure
- Secrets management follows industry best practices

### Data Protection Compliance
- No user data is stored or persisted beyond session
- Chat history is not saved to any permanent storage
- User queries are processed in-memory only
- No personal information is collected or transmitted

## Non-Functional Requirements

### Performance
- Response time under 3 seconds for typical queries
- Supports concurrent users without degradation
- Efficient vector search operations
- Optimized content retrieval algorithms

### Scalability
- Horizontal scaling support for increased user load
- Efficient indexing process for growing content
- Database performance optimization
- Caching mechanisms for frequently accessed content

### Maintainability
- Clean, well-documented codebase
- Modular architecture for easy updates
- Comprehensive logging and monitoring
- Automated testing for all components

### Observability / Logging
- Detailed request/response logging
- Performance metrics collection
- Error tracking and alerting
- Health monitoring endpoints

## Integration Notes

### How Frontend Connects to Backend
- Frontend makes HTTP requests to backend API endpoints
- RESTful API design with JSON request/response format
- Frontend handles authentication and API key management
- Connection timeout and retry mechanisms implemented

### How it Embeds in the Existing Docusaurus Website
- Chat widget is loaded as a React component
- Widget is injected into all pages via Docusaurus configuration
- Respects Docusaurus theme and styling system
- No interference with existing website functionality

## Assumptions & Constraints

### Allowed Stack
- Python for backend implementation
- FastAPI for web framework
- Qdrant for vector database
- Cohere embeddings for content vectorization
- OpenAI Agents SDK for response generation
- ChatKit for frontend chat UI component

### Website Content is the Only Source
- All knowledge comes from PhysicalAI & Humanoid Robotics textbook content
- No external data sources or APIs used for knowledge
- Content is extracted from Docusaurus documentation files
- Indexing is limited to the course material only