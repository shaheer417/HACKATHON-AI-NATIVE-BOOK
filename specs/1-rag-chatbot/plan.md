<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->
# Implementation Plan: RAG Chatbot

**Branch**: `1-rag-chatbot` | **Date**: 2025-11-30 | **Spec**: `specs/1-rag-chatbot/spec.md`
**Input**: Feature specification from `/specs/1-rag-chatbot/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

To execute the generation of a Docusaurus-based technical book with an integrated RAG chatbot, following the specifications laid out in `sp.constitution.yaml` and `rag_chatbot_sp_spec.md`. The RAG Chatbot will consist of a FastAPI backend for core logic (indexing, chat, database interaction) and a React frontend component for the UI, embedded within the Docusaurus site.

## Technical Context

**Language/Version**: Python 3.10+ (FastAPI), Node.js 18+ (Docusaurus/React)
**Primary Dependencies**: Backend: `FastAPI`, `qdrant-client`, `psycopg2-binary`, `sqlalchemy`, `openai`, `langchain`, `python-dotenv`. Frontend: `React`, `Docusaurus`, `axios`/`fetch`.
**Storage**: Qdrant Cloud (vector DB for embeddings), Neon Serverless Postgres (relational DB for chat history).
**Testing**: Backend: `pytest`. Frontend: `Jest`, `React Testing Library`. (Assumption: User did not specify, these are standard choices).
**Target Platform**: GitHub Pages (Docusaurus frontend), Vercel/Render (FastAPI backend).
**Project Type**: Web application (Frontend + Backend).
**Performance Goals**: Chat response p95 latency < 500ms; Indexing 100 markdown files < 5 minutes. (Assumption: User did not specify, these are reasonable starting goals).
**Constraints**: Chatbot is a floating widget on all pages; supports general book questions and specific questions about user-highlighted text.
**Scale/Scope**: Entire technical book content, modular chapter generation, supporting multiple skill levels per chapter.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **I. AI-Driven Development**: The project explicitly uses Spec-Kit Plus and Claude Code for content and code generation.
- [x] **II. Modular Content Generation**: The plan outlines chapter-by-chapter content generation with individual specs, plans, and tasks.
- [x] **III. Docusaurus & FastAPI Architecture**: The plan adheres to this bifurcated architecture.
- [x] **IV. Vector & Relational Database Usage**: Qdrant and Neon Postgres are specified as per the constitution.
- [x] **V. Deployment Strategy**: GitHub Pages, Vercel/Render are consistent with the constitution.
- [x] **VI. Chatbot Functionality**: The plan details the RAG chatbot's embedding, query types, and indexing process.

## Project Structure

### Documentation (this feature)

```text
specs/1-rag-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── app/                  # FastAPI application
│   ├── api/
│   │   ├── __init__.py
│   │   └── endpoints.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py     # Environment variable loading
│   │   └── db.py         # Database initialization
│   ├── models/           # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── chat_history.py
│   ├── services/         # RAG logic, Qdrant interaction
│   │   ├── __init__.py
│   │   ├── embedding.py
│   │   ├── qdrant_client.py
│   │   ├── text_splitter.py
│   │   └── rag_pipeline.py
│   └── main.py           # FastAPI app entry point
├── tests/
│   ├── unit/
│   ├── integration/
│   └── contract/
└── requirements.txt

frontend/                 # Docusaurus project root
├── docs/                 # Markdown files for book chapters
│   ├── chapter-1/
│   │   ├── beginner.md
│   │   ├── intermediate.md
│   │   └── advanced.md
│   ├── chapter-2/
│   │   ├── beginner.md
│   │   ├── intermediate.md
│   │   └── advanced.md
│   └── chapter-3/
│       ├── beginner.md
│       ├── intermediate.md
│       └── advanced.md
├── src/
│   ├── components/
│   ├── theme/            # Docusaurus theme overrides
│   │   ├── RAGChatbot/   # Custom React component for chatbot
│   │   │   ├── index.js
│   │   │   └── styles.module.css
│   │   └── Layout/       # Swizzled Layout for chatbot integration
│   │       └── index.js
│   └── pages/
├── static/
├── docusaurus.config.js
├── sidebars.js
└── package.json

.env.example                # Example environment variables
```

**Structure Decision**: The project will adopt a monorepo-like structure with distinct `backend/` and `frontend/` directories, allowing for clear separation of concerns while being managed within a single repository. The Docusaurus `src/theme` will be extended with a custom `RAGChatbot` component and the main `Layout` swizzled to embed the chatbot globally.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | N/A |
