# RAG Chatbot Implementation Plan

## Technical Context

- **Project**: PhysicalAI & Humanoid Robotics textbook website
- **Feature**: RAG Chatbot for Q&A functionality
- **Backend**: FastAPI, Python
- **Database**: Qdrant vector database
- **Embeddings**: Cohere API
- **AI Response**: OpenAI Agents SDK
- **Frontend**: ChatKit widget in Docusaurus site
- **Location**: All code in /backend directory
- **Configuration**: Environment variables via .env file

## Constitution Compliance Check

- ✅ All RAG chatbot code lives in /backend folder
- ✅ No backend code leaks into Docusaurus build/runtime
- ✅ Frontend communicates ONLY via HTTP API
- ✅ Failure of chatbot will NOT break website
- ✅ Using approved stack: FastAPI, Qdrant, Cohere, OpenAI Agents SDK, ChatKit
- ✅ Environment variables via .env file only
- ✅ No hardcoded secrets, URLs, or keys
- ✅ Chatbot knowledge source = website content ONLY
- ✅ Data ingestion is deterministic and reproducible
- ✅ No hallucinations outside indexed website content
- ✅ Frontend appears as floating widget on bottom-right
- ✅ Styling adapts to website theme (light/dark compatible)
- ✅ UI is non-blocking, lazy-loaded, performance-safe
- ✅ No global CSS pollution
- ✅ All required values requested explicitly and written to .env
- ✅ Zero runtime errors requirement
- ✅ All APIs are typed and validated

## PHASE 0 — Validation & Environment

### Step 0.1: Verify Python Environment
- **ID**: P0S1
- **Description**: Verify Python 3.9+ and required tools are available
- **Inputs**: System environment
- **Actions**: Check Python version, pip, virtual environment tools
- **Expected Outputs**: Python 3.9+ confirmed, virtual environment tools available
- **Verification Method**: Run `python --version` and check virtual environment creation
- **Failure Conditions**: Python <3.9, missing virtual environment tools

### Step 0.2: Install and Verify Dependencies
- **ID**: P0S2
- **Description**: Install and verify FastAPI, Qdrant, Cohere, OpenAI Agents SDK, ChatKit
- **Inputs**: Package requirements
- **Actions**: Install required Python packages and verify versions
- **Expected Outputs**: All packages installed and accessible
- **Verification Method**: Import and version checks
- **Failure Conditions**: Package installation fails or incompatible versions

### Step 0.3: Validate MCP Connectivity
- **ID**: P0S3
- **Description**: Validate Context7 MCP server connectivity for documentation validation
- **Inputs**: MCP server availability
- **Actions**: Connect to MCP server and verify documentation access
- **Expected Outputs**: MCP server connection successful
- **Verification Method**: Successful API call to MCP server
- **Failure Conditions**: MCP server unavailable or authentication fails

## PHASE 1 — Backend Initialization

### Step 1.1: Create FastAPI Project Structure
- **ID**: P1S1
- **Description**: Create proper directory structure for FastAPI backend
- **Inputs**: Project requirements from spec
- **Actions**: Create app.py, main module, config directory, models directory, routes directory
- **Expected Outputs**: Clean FastAPI project structure in /backend
- **Verification Method**: Directory structure matches expected layout
- **Failure Conditions**: Directory structure doesn't match requirements

### Step 1.2: Create Environment Configuration
- **ID**: P1S2
- **Description**: Create .env file template with all required variables
- **Inputs**: Environment variable requirements from spec
- **Actions**: Create .env.example with QDRANT_URL, QDRANT_API_KEY, COHERE_API_KEY, OPENAI_API_KEY, QDRANT_COLLECTION_NAME, BACKEND_PORT, BACKEND_HOST
- **Expected Outputs**: .env.example file with all required variables
- **Verification Method**: File contains all required environment variables
- **Failure Conditions**: Missing required environment variables

### Step 1.3: Validate Backend Structure
- **ID**: P1S3
- **Description**: Validate complete backend folder structure
- **Inputs**: Created backend structure
- **Actions**: Verify all required directories and files exist
- **Expected Outputs**: Complete backend structure validated
- **Verification Method**: Directory tree matches expected structure
- **Failure Conditions**: Missing required directories or files

## PHASE 2 — Vector Database Setup

### Step 2.1: Configure Qdrant Client
- **ID**: P2S1
- **Description**: Create Qdrant client configuration with environment variables
- **Inputs**: QDRANT_URL and QDRANT_API_KEY from environment
- **Actions**: Create Qdrant client initialization with proper error handling
- **Expected Outputs**: Configured Qdrant client ready for use
- **Verification Method**: Client can connect to Qdrant server
- **Failure Conditions**: Qdrant connection fails or invalid configuration

### Step 2.2: Set Up Qdrant Collection
- **ID**: P2S2
- **Description**: Create collection for website content with proper schema
- **Inputs**: QDRANT_COLLECTION_NAME from environment, embedding dimensions
- **Actions**: Create collection with Cohere embedding vector size, set up payload schema
- **Expected Outputs**: Qdrant collection ready for document storage
- **Verification Method**: Collection exists and is accessible
- **Failure Conditions**: Collection creation fails or schema invalid

### Step 2.3: Verify Embedding Schema
- **ID**: P2S3
- **Description**: Validate embedding schema and indexing logic
- **Inputs**: Cohere embedding model specifications
- **Actions**: Test embedding creation and storage logic
- **Expected Outputs**: Valid embedding schema ready for content
- **Verification Method**: Schema matches Cohere embedding dimensions
- **Failure Conditions**: Schema mismatch or invalid embedding dimensions

### Step 2.4: Validate Database Connection
- **ID**: P2S4
- **Description**: Test complete database connection and operations
- **Inputs**: Configured Qdrant client and collection
- **Actions**: Perform test operations on the database
- **Expected Outputs**: Database connection works properly
- **Verification Method**: Successful database operations
- **Failure Conditions**: Database operations fail

## PHASE 3 — Data Ingestion & Embeddings

### Step 3.1: Load Website Content
- **ID**: P3S1
- **Description**: Load website content from Docusaurus docs/ directory deterministically
- **Inputs**: Website content from docs/ directory
- **Actions**: Read and parse documentation files with consistent order
- **Expected Outputs**: Structured content ready for embedding
- **Verification Method**: Content loaded in deterministic order
- **Failure Conditions**: Content loading fails or non-deterministic loading

### Step 3.2: Generate Cohere Embeddings
- **ID**: P3S2
- **Description**: Generate embeddings for website content using Cohere API
- **Inputs**: Loaded website content, COHERE_API_KEY from environment
- **Actions**: Convert content to embeddings via Cohere API
- **Expected Outputs**: Embedding vectors for all content
- **Verification Method**: Embeddings generated successfully
- **Failure Conditions**: Embedding generation fails or API key invalid

### Step 3.3: Store Embeddings in Qdrant
- **ID**: P3S3
- **Description**: Store generated embeddings in Qdrant database
- **Inputs**: Generated embeddings and content metadata
- **Actions**: Insert embeddings into Qdrant collection with proper payload
- **Expected Outputs**: Embeddings stored in database with metadata
- **Verification Method**: Data exists in Qdrant collection
- **Failure Conditions**: Storage fails or data integrity issues

### Step 3.4: Verify Ingestion Completeness
- **ID**: P3S4
- **Description**: Verify all content was ingested correctly and completely
- **Inputs**: Original content and stored embeddings
- **Actions**: Compare content counts and verify integrity
- **Expected Outputs**: Complete and accurate ingestion
- **Verification Method**: All content accounted for in database
- **Failure Conditions**: Missing or corrupted content

## PHASE 4 — Backend API Implementation

### Step 4.1: Create API Endpoints Structure
- **ID**: P4S1
- **Description**: Create route structure for all required API endpoints
- **Inputs**: API requirements from spec
- **Actions**: Create routes for /api/chat, /health, /api/index, /api/status
- **Expected Outputs**: Route structure with proper endpoints
- **Verification Method**: Endpoints accessible and properly routed
- **Failure Conditions**: Endpoints not accessible or routing errors

### Step 4.2: Implement Chat Endpoint
- **ID**: P4S2
- **Description**: Implement POST /api/chat endpoint with RAG logic
- **Inputs**: User query, vector database, Cohere/OpenAI APIs
- **Actions**: Query vectorization, similarity search, response generation
- **Expected Outputs**: Generated response based on retrieved context
- **Verification Method**: Endpoint returns valid responses to queries
- **Failure Conditions**: Endpoint fails or returns invalid responses

### Step 4.3: Implement Health Endpoint
- **ID**: P4S3
- **Description**: Implement GET /health endpoint for service monitoring
- **Inputs**: Service status
- **Actions**: Return service health status
- **Expected Outputs**: Health status response
- **Verification Method**: Endpoint returns health status correctly
- **Failure Conditions**: Health check fails

### Step 4.4: Implement Indexing Endpoint
- **ID**: P4S4
- **Description**: Implement POST /api/index endpoint for content reindexing
- **Inputs**: Admin authentication, content source
- **Actions**: Reindex website content into vector database
- **Expected Outputs**: Indexing status and completion
- **Verification Method**: Content reindexed successfully
- **Failure Conditions**: Indexing fails or authentication issues

### Step 4.5: Implement Status Endpoint
- **ID**: P4S5
- **Description**: Implement GET /api/status endpoint for system status
- **Inputs**: System status information
- **Actions**: Return indexing status and available content
- **Expected Outputs**: Status information response
- **Verification Method**: Endpoint returns accurate status
- **Failure Conditions**: Status retrieval fails

### Step 4.6: Integrate OpenAI Agents SDK
- **ID**: P4S6
- **Description**: Integrate OpenAI Agents SDK for response generation
- **Inputs**: Retrieved context, user query, OPENAI_API_KEY
- **Actions**: Create agent that uses context for response generation
- **Expected Outputs**: AI-generated responses grounded in context
- **Verification Method**: Responses are contextually relevant and accurate
- **Failure Conditions**: Agent integration fails or responses invalid

### Step 4.7: Implement Error Handling
- **ID**: P4S7
- **Description**: Implement comprehensive error handling and fallbacks
- **Inputs**: Error conditions and fallback responses
- **Actions**: Add try-catch blocks, validation, and graceful degradation
- **Expected Outputs**: Proper error responses and fallbacks
- **Verification Method**: Errors handled gracefully without crashes
- **Failure Conditions**: Unhandled exceptions or crashes

### Step 4.8: Validate API Outputs
- **ID**: P4S8
- **Description**: Validate all API outputs, error handling, and fallback logic
- **Inputs**: All implemented API endpoints
- **Actions**: Test all endpoints with various inputs and edge cases
- **Expected Outputs**: Valid and consistent API responses
- **Verification Method**: All endpoints return expected outputs
- **Failure Conditions**: Invalid responses or unhandled cases

## PHASE 5 — Frontend Chat Widget

### Step 5.1: Integrate ChatKit Library
- **ID**: P5S1
- **Description**: Install and integrate ChatKit into Docusaurus site
- **Inputs**: Docusaurus project structure, ChatKit library
- **Actions**: Add ChatKit dependency and basic integration
- **Expected Outputs**: ChatKit library available in project
- **Verification Method**: ChatKit components can be imported
- **Failure Conditions**: Library installation or integration fails

### Step 5.2: Position Widget Bottom-Right
- **ID**: P5S2
- **Description**: Position chat widget in bottom-right corner of all pages
- **Inputs**: ChatKit component, CSS styling
- **Actions**: Apply positioning styles for bottom-right placement
- **Expected Outputs**: Widget appears in correct position
- **Verification Method**: Widget positioned correctly on all page types
- **Failure Conditions**: Incorrect positioning or layout issues

### Step 5.3: Apply Website Theme
- **ID**: P5S3
- **Description**: Style ChatKit to match website's theme and color scheme
- **Inputs**: Website theme variables and CSS
- **Actions**: Customize ChatKit appearance to match website
- **Expected Outputs**: ChatKit styled consistently with website
- **Verification Method**: Visual consistency with website theme
- **Failure Conditions**: Theme mismatch or styling conflicts

### Step 5.4: Implement Lazy Loading
- **ID**: P5S4
- **Description**: Implement lazy loading and non-blocking behavior
- **Inputs**: ChatKit component, loading strategies
- **Actions**: Load widget asynchronously without blocking page rendering
- **Expected Outputs**: Non-blocking widget loading
- **Verification Method**: Page loads without widget blocking
- **Failure Conditions**: Widget blocks page rendering

### Step 5.5: Validate Chat Responsiveness
- **ID**: P5S5
- **Description**: Validate chat widget responsiveness and display
- **Inputs**: Different screen sizes and devices
- **Actions**: Test widget behavior across responsive breakpoints
- **Expected Outputs**: Responsive widget behavior
- **Verification Method**: Widget works correctly on all screen sizes
- **Failure Conditions**: Responsive issues or layout problems

## PHASE 6 — End-to-End Integration

### Step 6.1: Connect Frontend to Backend
- **ID**: P6S1
- **Description**: Connect frontend ChatKit to FastAPI backend API
- **Inputs**: Backend API endpoints, frontend configuration
- **Actions**: Configure API communication between frontend and backend
- **Expected Outputs**: Successful communication between components
- **Verification Method**: API requests/responses work correctly
- **Failure Conditions**: Communication failures or CORS issues

### Step 6.2: Test Full RAG Workflow
- **ID**: P6S2
- **Description**: Test complete RAG workflow with sample queries
- **Inputs**: Sample user queries, indexed content
- **Actions**: Execute end-to-end queries through UI to backend
- **Expected Outputs**: Complete RAG responses from user query to display
- **Verification Method**: Full workflow functions correctly
- **Failure Conditions**: Workflow breaks at any step

### Step 6.3: Validate Deterministic Answers
- **ID**: P6S3
- **Description**: Validate that answers are deterministic and consistent
- **Inputs**: Repeated identical queries
- **Actions**: Test same queries multiple times for consistency
- **Expected Outputs**: Consistent responses for identical queries
- **Verification Method**: Identical queries produce identical results
- **Failure Conditions**: Non-deterministic or inconsistent responses

### Step 6.4: Validate Styling and Error Handling
- **ID**: P6S4
- **Description**: Validate frontend styling and error handling
- **Inputs**: Various error conditions and UI states
- **Actions**: Test error states and styling consistency
- **Expected Outputs**: Proper error handling and consistent styling
- **Verification Method**: Errors handled gracefully, styling consistent
- **Failure Conditions**: UI errors or styling inconsistencies

## PHASE 7 — Quality & Stability

### Step 7.1: Full Build and Run Tests
- **ID**: P7S1
- **Description**: Execute full build process and run all tests
- **Inputs**: Complete implementation, test suite
- **Actions**: Build and test both frontend and backend
- **Expected Outputs**: Successful build and test execution
- **Verification Method**: All tests pass, build succeeds
- **Failure Conditions**: Build failures or test failures

### Step 7.2: Verify Zero Runtime Errors
- **ID**: P7S2
- **Description**: Verify zero runtime errors and console warnings
- **Inputs**: Running application
- **Actions**: Monitor console for errors and warnings
- **Expected Outputs**: Zero errors and warnings in console
- **Verification Method**: Clean console output
- **Failure Conditions**: Runtime errors or console warnings

### Step 7.3: Confirm Typed APIs
- **ID**: P7S3
- **Description**: Confirm backend APIs are properly typed
- **Inputs**: Backend API implementation
- **Actions**: Verify type annotations and validation
- **Expected Outputs**: Properly typed API endpoints
- **Verification Method**: Type checking passes, validation works
- **Failure Conditions**: Type errors or validation failures

### Step 7.4: Confirm TypeScript Correctness
- **ID**: P7S4
- **Description**: Confirm strict TypeScript correctness in frontend
- **Inputs**: Frontend TypeScript code
- **Actions**: Run TypeScript compiler with strict settings
- **Expected Outputs**: TypeScript compilation succeeds
- **Verification Method**: No TypeScript errors
- **Failure Conditions**: TypeScript compilation errors

### Step 7.5: Confirm Python Type Correctness
- **ID**: P7S5
- **Description**: Confirm Python type correctness in backend
- **Inputs**: Backend Python code
- **Actions**: Run type checking tools (mypy) on Python code
- **Expected Outputs**: Python type checking passes
- **Verification Method**: No type errors reported
- **Failure Conditions**: Python type errors

## PHASE 8 — Deployment Readiness

### Step 8.1: Document Environment Variables
- **ID**: P8S1
- **Description**: Document all required environment variables
- **Inputs**: Implemented configuration system
- **Actions**: Create comprehensive documentation for all env vars
- **Expected Outputs**: Complete environment variable documentation
- **Verification Method**: Documentation covers all required variables
- **Failure Conditions**: Missing or incomplete documentation

### Step 8.2: Validate Production Build
- **ID**: P8S2
- **Description**: Validate production build of both frontend and backend
- **Inputs**: Production build configuration
- **Actions**: Execute production build process
- **Expected Outputs**: Successful production build
- **Verification Method**: Production build completes without errors
- **Failure Conditions**: Production build failures

### Step 8.3: Confirm User Access Readiness
- **ID**: P8S3
- **Description**: Confirm system is ready for user access
- **Inputs**: Complete implementation
- **Actions**: Final validation of all functionality
- **Expected Outputs**: Fully functional system ready for users
- **Verification Method**: All features work as specified
- **Failure Conditions**: Unfinished or broken functionality

## Error Prevention Rules

### Qdrant Collection Detection
- Validate collection schema before data insertion
- Check collection exists and is accessible
- Verify proper vector dimensions match Cohere embeddings

### Embedding Generation Error Detection
- Validate API key access before generation
- Check content format compatibility
- Monitor for rate limiting or quota issues

### API Endpoint Failure Detection
- Implement health checks for all endpoints
- Monitor response times and error rates
- Validate request/response schemas

### ChatKit UI Issue Detection
- Test widget loading across all pages
- Validate responsive behavior
- Check theme consistency

### Runtime and Type Error Detection
- Implement comprehensive logging
- Run type checking in CI
- Monitor application performance

## Rollback & Safety

### Safe Rollback Points
- After each phase completion
- Before database modifications
- Before deployment

### Recovery from Failed Phases
- Revert to last known good state
- Clear any partial database changes
- Restore previous configuration

### File Modification Constraints
- Backend files only in /backend directory
- Frontend changes only in Docusaurus structure
- Configuration changes only in designated files

## Success Definition

This plan is successful when:
- ✅ RAG chatbot functions correctly in bottom-right of website
- ✅ All API calls return deterministic answers
- ✅ Website content is the only source for responses
- ✅ Zero errors, warnings, or runtime issues
- ✅ Frontend and backend fully integrated
- ✅ All constitution.md rules respected
- ✅ All spec.md requirements implemented