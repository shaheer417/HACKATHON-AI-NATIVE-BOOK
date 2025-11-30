Project Checklists

This file contains the combined checklists for UX, Backend, Content Generation, and Deployment based on the project's specification documents.

---

## UX Checklist

- [ ] A floating action button (FAB) is fixed to the bottom-right of the screen.
- [ ] Clicking the FAB opens a modal or sliding pane for the chat window.
- [ ] The chat window correctly displays conversation history.
- [ ] User messages and bot messages have distinct styling.
- [ ] The chat window contains a text input field and a send button.
- [ ] A loading indicator is displayed while the backend is processing a request.
- [ ] When a user highlights text, a small button reading "Ask about this" appears near the selection.
- [ ] Clicking the "Ask about this" button opens the chat and passes the selected text to the API.
- [ ] The `RAGChatbot` React component is successfully injected into the main Docusaurus layout and appears on every page.
- [ ] The Docusaurus sidebar navigation is correctly configured for all three chapters and their respective levels (beginner, intermediate, advanced).

---

## Backend Checklist

- [ ] FastAPI application is initialized.
- [ ] CORS middleware is correctly configured.
- [ ] The `/api/chat` endpoint is created and accepts POST requests.
- [ ] The `/api/index` endpoint is created and accepts POST requests.
- [ ] Environment variables are loaded correctly (`OPENAI_API_KEY`, `QDRANT_URL`, etc.).
- [ ] OpenAI client is initialized.
- [ ] Qdrant client is initialized.
- [ ] Neon Postgres (SQLAlchemy) client is initialized.
- [ ] The indexing pipeline can scan the `../docs` directory for `.md` files.
- [ ] Text is correctly chunked using a text splitter.
- [ ] Embeddings are generated for text chunks using `text-embedding-3-small`.
- [ ] Vectors are successfully upserted into the Qdrant `docusaurus_book` collection.
- [ ] The chat pipeline correctly creates an embedding for the user's query.
- [ ] The chat pipeline performs a similarity search against the Qdrant collection.
- [ ] The LLM prompt is constructed with the user's query and retrieved context.
- [ ] The chat pipeline successfully generates a response from the OpenAI API.
- [ ] The `chat_history` table exists in the Neon Postgres database with the correct schema.
- [ ] Conversation history is successfully saved to the Postgres database.
- [ ] The `requirements.txt` file lists all necessary dependencies.

---

## Content Generation Checklist

- [ ] Directory `docs/chapter-1` is created.
- [ ] `docs/chapter-1/beginner.md` is generated according to spec.
- [ ] `docs/chapter-1/intermediate.md` is generated according to spec.
- [ ] `docs/chapter-1/advanced.md` is generated according to spec.
- [ ] Directory `docs/chapter-2` is created.
- [ ] `docs/chapter-2/beginner.md` is generated according to spec.
- [ ] `docs/chapter-2/intermediate.md` is generated according to spec.
- [ ] `docs/chapter-2/advanced.md` is generated according to spec.
- [ ] Directory `docs/chapter-3` is created.
- [ ] `docs/chapter-3/beginner.md` is generated according to spec.
- [ ] `docs/chapter-3/intermediate.md` is generated according to spec.
- [ ] `docs/chapter-3/advanced.md` is generated according to spec.
- [ ] All generated content is well-structured with clear headings and runnable code blocks.

---

## Deployment & Documentation Checklist

- [ ] A comprehensive `README.md` is created in the project root.
- [ ] The `README.md` includes a project overview.
- [ ] The `README.md` includes instructions for setting up environment variables.
- [ ] The `README.md` includes steps to install all dependencies (`npm` and `pip`).
- [ ] The `README.md` explains how to run both Docusaurus and FastAPI servers.
- [ ] The `README.md` explains how to trigger the content indexing script.
- [ ] A `.env.example` file is created in the `backend` directory.
- [ ] A GitHub Actions workflow file is created at `.github/workflows/deploy.yml`.
- [ ] The workflow is configured to deploy the Docusaurus site to GitHub Pages.
- [ ] (Optional) A `Dockerfile` is created for the backend FastAPI application.
