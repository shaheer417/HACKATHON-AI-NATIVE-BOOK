# Quick Implementation Commands

This file contains ready-to-run commands for implementing each phase of the RAG Chatbot project.

---

## Phase 1: Setup

### Complete Remaining Tasks

```bash
# T004: Initialize Docusaurus (run from project root)
npx create-docusaurus@latest frontend classic

# Verify Docusaurus installation
cd frontend
npm start
# Press Ctrl+C to stop after verification
cd ..
```

---

## Phase 2: Foundational

### T006: Create backend/requirements.txt

```bash
# Create requirements.txt
cat > backend/requirements.txt << 'EOF'
# Web Framework
fastapi==0.104.1
uvicorn[standard]==0.24.0
python-multipart==0.0.6

# Vector Database
qdrant-client==1.7.0

# Database
psycopg2-binary==2.9.9
sqlalchemy==2.0.23

# AI/ML
openai==1.3.7
langchain==0.0.340
langchain-openai==0.0.2

# Utilities
python-dotenv==1.0.0
pydantic==2.5.0
pydantic-settings==2.1.0

# Development
pytest==7.4.3
pytest-asyncio==0.21.1
httpx==0.25.2
EOF
```

### T007: Add Docusaurus dependencies

```bash
# Navigate to frontend
cd frontend

# Install additional dependencies
npm install --save @docusaurus/theme-classic @docusaurus/preset-classic

# Return to root
cd ..
```

### T008: Create config.py

```bash
# Create the config file (see detailed implementation below)
```

### T009: Create db.py

```bash
# Create the database file (see detailed implementation below)
```

### T010: Create qdrant_client.py

```bash
# Create the Qdrant client file (see detailed implementation below)
```

### T011: Create embedding.py and rag_pipeline.py

```bash
# Create the OpenAI integration files (see detailed implementation below)
```

---

## Phase 3: Backend Development

### Install Backend Dependencies

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Return to root
cd ..
```

### Run Backend Server

```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Test Backend Endpoints

```bash
# Test root endpoint
curl http://localhost:8000/

# Test health endpoint
curl http://localhost:8000/health

# Test index endpoint (after implementation)
curl -X POST http://localhost:8000/api/index

# Test chat endpoint (after implementation)
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is RAG?", "session_id": "test-session"}'
```

---

## Phase 4: Frontend Development

### Install Frontend Dependencies

```bash
cd frontend
npm install
```

### Run Frontend Dev Server

```bash
cd frontend
npm start
```

### Build Frontend for Production

```bash
cd frontend
npm run build
```

### Test Frontend Build

```bash
cd frontend
npm run serve
```

---

## Phase 5: Deployment

### Setup GitHub Actions

```bash
# Create GitHub workflows directory
mkdir -p .github/workflows
```

### Deploy to GitHub Pages (Frontend)

```bash
cd frontend
npm run deploy
```

---

## Environment Setup

### Create .env file

```bash
# Copy example file
cp .env.example .env

# Edit .env with your actual values
# On Windows:
notepad .env
# On macOS/Linux:
# nano .env
```

### Example .env values:

```env
OPENAI_API_KEY=sk-your-actual-openai-key-here
QDRANT_URL=https://your-qdrant-instance.qdrant.io
QDRANT_API_KEY=your-qdrant-api-key-here
NEON_DB_CONNECTION_STRING=postgresql://user:password@ep-your-instance.region.aws.neon.tech/dbname?sslmode=require
```

---

## Testing Commands

### Backend Tests

```bash
cd backend

# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/unit/test_embedding.py

# Run integration tests
pytest tests/integration/
```

### Frontend Tests

```bash
cd frontend

# Run tests
npm test

# Run tests with coverage
npm test -- --coverage
```

---

## Database Setup

### Create Neon Database

1. Go to https://neon.tech
2. Create a new project
3. Copy the connection string
4. Add to .env file

### Create Qdrant Collection

```python
# Run this Python script to create collection
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

client = QdrantClient(
    url="your-qdrant-url",
    api_key="your-api-key"
)

client.create_collection(
    collection_name="ai_book_content",
    vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
)
```

---

## Git Commands

### Commit Phase 1

```bash
git add .
git commit -m "feat: complete Phase 1 - project setup"
git push
```

### Commit Phase 2

```bash
git add .
git commit -m "feat: complete Phase 2 - foundational setup"
git push
```

### Commit Phase 3

```bash
git add .
git commit -m "feat: complete Phase 3 - backend implementation"
git push
```

### Commit Phase 4

```bash
git add .
git commit -m "feat: complete Phase 4 - frontend implementation"
git push
```

### Commit Phase 5

```bash
git add .
git commit -m "feat: complete Phase 5 - deployment and polish"
git push
```

---

## Troubleshooting

### Backend won't start

```bash
# Check Python version (should be 3.8+)
python --version

# Reinstall dependencies
cd backend
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Frontend won't start

```bash
# Check Node version (should be 16+)
node --version

# Clear cache and reinstall
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Database connection issues

```bash
# Test database connection
python -c "from sqlalchemy import create_engine; engine = create_engine('your-connection-string'); print('Connected!' if engine.connect() else 'Failed')"
```

### Qdrant connection issues

```bash
# Test Qdrant connection
python -c "from qdrant_client import QdrantClient; client = QdrantClient(url='your-url', api_key='your-key'); print(client.get_collections())"
```

---

## Useful Development Commands

### Watch Backend Logs

```bash
cd backend
python -m uvicorn app.main:app --reload --log-level debug
```

### Watch Frontend Logs

```bash
cd frontend
npm start -- --verbose
```

### Format Code

```bash
# Backend (Python)
cd backend
pip install black
black app/

# Frontend (JavaScript)
cd frontend
npm install --save-dev prettier
npx prettier --write "src/**/*.{js,jsx,ts,tsx,css,md}"
```

### Lint Code

```bash
# Backend (Python)
cd backend
pip install flake8
flake8 app/

# Frontend (JavaScript)
cd frontend
npm install --save-dev eslint
npx eslint src/
```

---

## Quick Reference

### Project Structure

```
AI-BOOK/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── services/
│   │   └── main.py
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── static/
│   ├── docs/
│   └── package.json
├── .env.example
├── .gitignore
└── README.md
```

### Port Usage

- Backend API: http://localhost:8000
- Frontend Dev: http://localhost:3000
- Backend Docs: http://localhost:8000/docs

### Important URLs

- FastAPI Docs: http://localhost:8000/docs
- FastAPI ReDoc: http://localhost:8000/redoc
- Docusaurus Site: http://localhost:3000

---

## Next Steps

1. ✅ Complete Phase 1 by running Docusaurus init
2. ⏭️ Move to Phase 2 and create requirements.txt
3. ⏭️ Implement configuration files
4. ⏭️ Start backend development
5. ⏭️ Build frontend components
6. ⏭️ Deploy and polish

Good luck! 🚀
