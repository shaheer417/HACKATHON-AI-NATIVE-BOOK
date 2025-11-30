# Tasks for Feature: 1-rag-chatbot

## Dependencies

- Completion Order of User Stories:
  - User Story 1 (RAG Chatbot Backend) must be substantially complete before User Story 2 (RAG Chatbot Frontend) can be fully integrated and tested, as the frontend depends on the backend API.

## Implementation Strategy

The project will follow an MVP-first approach, delivering core backend functionality, followed by the integrated frontend. Incremental delivery will be prioritized, ensuring each phase delivers a testable increment.

---

## Phase 1: Setup

**Goal**: Initialize the project structure and essential configuration files for both Docusaurus and FastAPI.

**Independent Test Criteria**:
- Core project directories exist.
- `.env.example` accurately reflects required environment variables.
- Basic Docusaurus and FastAPI projects are scaffolded and can run.

**Tasks**:

- [ ] T001 Create `backend/` directory for FastAPI application
- [ ] T002 Create `frontend/` directory for Docusaurus project
- [ ] T003 Generate `.env.example` with `OPENAI_API_KEY`, `QDRANT_URL`, `QDRANT_API_KEY`, `NEON_DB_CONNECTION_STRING` at project root (`.env.example`)
- [ ] T004 Initialize Docusaurus project within `frontend/` (`frontend/package.json`, `frontend/docusaurus.config.js`, etc.)
- [ ] T005 Create base FastAPI application structure within `backend/app/` (`backend/app/main.py`, `backend/app/api/`, `backend/app/core/`, `backend/app/models/`, `backend/app/services/`)

---


## Phase 2: Foundational

**Goal**: Set up core dependencies, database connections, and external API clients.

**Independent Test Criteria**:
- Backend Python dependencies are listed in `requirements.txt`.
- Frontend Node.js dependencies are listed in `package.json`.
- Database (Neon Postgres), Qdrant, and OpenAI clients can be initialized without errors.

**Tasks**:

- [ ] T006 Create `backend/requirements.txt` with `FastAPI`, `qdrant-client`, `psycopg2-binary`, `sqlalchemy`, `openai`, `langchain`, `python-dotenv` (`backend/requirements.txt`)
- [ ] T007 Add necessary Docusaurus and React dependencies to `frontend/package.json` (`frontend/package.json`)
- [ ] T008 Implement environment variable loading in `backend/app/core/config.py` (`backend/app/core/config.py`)
- [ ] T009 Implement Neon Postgres database initialization and session management in `backend/app/core/db.py` (`backend/app/core/db.py`)
- [ ] T010 Implement Qdrant client initialization in `backend/app/services/qdrant_client.py` (`backend/app/services/qdrant_client.py`)
- [ ] T011 Implement OpenAI client initialization for embeddings and chat completions (`backend/app/services/embedding.py`, `backend/app/services/rag_pipeline.py`)

---

## Phase 3: User Story 1: RAG Chatbot Backend (Core Logic)

**Goal**: Implement the FastAPI backend, including API endpoints, RAG pipeline, and database interaction for chat history.

**Independent Test Criteria**:
- Backend server starts successfully.
- `/api/index` endpoint can be called to index markdown files into Qdrant.
- `/api/chat` endpoint can receive queries, retrieve context, generate responses, and store history.
- Unit tests for core backend services pass.

**Tasks**:

- [ ] T012 [US1] Create SQLAlchemy model for `chat_history` in `backend/app/models/chat_history.py` (`backend/app/models/chat_history.py`)
- [ ] T013 [P] [US1] Implement text splitting logic in `backend/app/services/text_splitter.py` (`backend/app/services/text_splitter.py`)
- [ ] T014 [P] [US1] Implement embedding generation logic using OpenAI in `backend/app/services/embedding.py` (`backend/app/services/embedding.py`)
- [ ] T015 [US1] Implement the RAG pipeline logic (query embedding, Qdrant search, LLM prompt construction) in `backend/app/services/rag_pipeline.py` (`backend/app/services/rag_pipeline.py`)
- [ ] T016 [US1] Create FastAPI endpoint `/api/index` in `backend/app/api/endpoints.py` to trigger content indexing (`backend/app/api/endpoints.py`)
- [ ] T017 [US1] Implement content scanning and indexing pipeline for `/api/index` (read markdown, chunk, embed, upsert to Qdrant) (`backend/app/services/indexing.py`)
- [ ] T018 [US1] Create FastAPI endpoint `/api/chat` in `backend/app/api/endpoints.py` for chat interactions (`backend/app/api/endpoints.py`)
- [ ] T019 [US1] Implement chat logic for `/api/chat` (receive query, use RAG pipeline, store history, return response) (`backend/app/services/chat_service.py`)
- [ ] T020 [US1] Integrate API endpoints into `backend/app/main.py` (`backend/app/main.py`)
- [ ] T021 [P] [US1] Write unit tests for `embedding.py` (`backend/tests/unit/test_embedding.py`)
- [ ] T022 [P] [US1] Write unit tests for `text_splitter.py` (`backend/tests/unit/test_text_splitter.py`)
- [ ] T023 [P] [US1] Write unit tests for `qdrant_client.py` (`backend/tests/unit/test_qdrant_client.py`)
- [ ] T024 [P] [US1] Write integration tests for `/api/index` endpoint (`backend/tests/integration/test_indexing_api.py`)
- [ ] T025 [P] [US1] Write integration tests for `/api/chat` endpoint (`backend/tests/integration/test_chat_api.py`)

---

## Phase 4: User Story 2: RAG Chatbot Frontend (UI/UX)

**Goal**: Develop the React chatbot component and integrate it into the Docusaurus site with full UI/UX and state management.

**Independent Test Criteria**:
- Chatbot FAB is visible and opens/closes the chat window.
- Chat window displays conversation history correctly.
- User can send messages and receive responses from the backend.
- "Ask about this" feature correctly passes selected text to the chatbot.
- Frontend unit and integration tests pass.

**Tasks**:

- [ ] T026 [P] [US2] Create `frontend/src/theme/RAGChatbot/index.js` for the main React chatbot component (`frontend/src/theme/RAGChatbot/index.js`)
- [ ] T027 [P] [US2] Create `frontend/src/theme/RAGChatbot/styles.module.css` for chatbot styling (`frontend/src/theme/RAGChatbot/styles.module.css`)
- [ ] T028 [US2] Swizzle Docusaurus `Layout` component to embed the `RAGChatbot` component globally (`frontend/src/theme/Layout/index.js`)
- [ ] T029 [US2] Implement chat window UI: conversation history, text input, send button, loading indicator (`frontend/src/theme/RAGChatbot/index.js`)
- [ ] T030 [US2] Implement frontend state management for `is_open`, `messages`, `is_loading` (`frontend/src/theme/RAGChatbot/index.js`)
- [ ] T031 [US2] Implement API calls to the FastAPI backend (`/api/chat`) from the frontend (`frontend/src/theme/RAGChatbot/index.js`)
- [ ] T032 [US2] Implement the "Ask about this" feature for selected text, passing `context_text` to the API (`frontend/src/theme/RAGChatbot/index.js`, Docusaurus context)
- [ ] T033 [P] [US2] Write unit tests for `RAGChatbot` component (`frontend/tests/unit/test_RAGChatbot.test.js`)
- [ ] T034 [P] [US2] Write integration tests for chatbot interaction (`frontend/tests/integration/test_chatbot_e2e.test.js`)

---

## Phase 5: Polish & Cross-Cutting Concerns

**Goal**: Finalize documentation, deployment configurations, and perform overall project review.

**Independent Test Criteria**:
- `README.md` is comprehensive and accurate.
- Deployment scripts are functional for both frontend and backend.
- All configurations are finalized.

**Tasks**:

- [ ] T035 Create or update `README.md` with project overview, setup instructions, usage, and deployment notes (`README.md`)
- [ ] T036 Develop deployment script for Docusaurus to GitHub Pages (`.github/workflows/deploy-docusaurus.yml`)
- [ ] T037 Develop deployment script for FastAPI backend to Vercel/Render (`.github/workflows/deploy-fastapi.yml` or similar)
- [ ] T038 Review all generated code for adherence to best practices and idiomatic patterns (Codebase review)
- [ ] T039 Perform end-to-end testing of the integrated system (manual test / end-to-end script)

