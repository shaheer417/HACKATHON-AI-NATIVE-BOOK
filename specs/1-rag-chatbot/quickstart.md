# Quickstart: RAG Chatbot

This guide provides a quick overview to get the RAG Chatbot up and running for development and testing.

## 1. Environment Setup

Before you begin, ensure you have the following installed:

- **Python 3.10+** (for FastAPI backend)
- **Node.js 18+ and npm/yarn** (for Docusaurus frontend)
- **Git**

### 1.1. Clone the Repository

```bash
git clone [REPOSITORY_URL]
cd [REPOSITORY_NAME]
```

### 1.2. Environment Variables

Create a `.env` file in the project root based on the `.env.example` file. You will need to populate it with your specific credentials:

```ini
OPENAI_API_KEY="your_openai_api_key_here"
QDRANT_URL="your_qdrant_cloud_url_here"
QDRANT_API_KEY="your_qdrant_api_key_here"
NEON_DB_CONNECTION_STRING="your_neon_postgres_connection_string_here"
```

## 2. Backend Setup (FastAPI)

Navigate to the `backend/` directory and install the Python dependencies:

```bash
cd backend
pip install -r requirements.txt
```

### 2.1. Run the Backend Server

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

The backend API will be available at `http://127.0.0.1:8000` (default).

### 2.2. Index the Book Content

Once the backend is running, you can trigger the indexing process. This will read your Docusaurus markdown files (`frontend/docs/`), create embeddings, and store them in Qdrant. You can use `curl` or a tool like Postman/Insomnia:

```bash
curl -X POST http://127.0.0.1:8000/api/index
```

## 3. Frontend Setup (Docusaurus)

Navigate to the `frontend/` directory and install the Node.js dependencies:

```bash
cd frontend
npm install  # or yarn install
```

### 3.1. Run the Docusaurus Development Server

Start the Docusaurus application:

```bash
npm start  # or yarn start
```

The Docusaurus site will open in your browser, typically at `http://localhost:3000`. The RAG chatbot component should be integrated and visible.

## 4. Testing the Chatbot

- Interact with the floating chatbot widget on any page.
- Highlight text on a Docusaurus page and use the "Ask about this" feature to test context-specific queries.

## Next Steps

- Develop content for Docusaurus chapters (`frontend/docs/`).
- Implement unit and integration tests for both frontend and backend components.
- Configure CI/CD pipelines for deployment to GitHub Pages (frontend) and Vercel/Render (backend).
