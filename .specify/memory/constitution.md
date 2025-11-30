<!--
Version change: None → 1.0.0
Modified principles:
   -[BOOK_NAME]-> PYSICAL AI AND HUMANOID ROBOTICS
     - [PROJECT_NAME] → AI-Driven Technical Book with RAG Chatbot
  - [PRINCIPLE_1_NAME] → I. AI-Driven Development
  - [PRINCIPLE_2_NAME] → II. Modular Content Generation
  - [PRINCIPLE_3_NAME] → III. Docusaurus & FastAPI Architecture
  - [PRINCIPLE_4_NAME] → IV. Vector & Relational Database Usage
  - [PRINCIPLE_5_NAME] → V. Deployment Strategy
  - [PRINCIPLE_6_NAME] → VI. Chatbot Functionality
Added sections: Global Project Setup Plan, RAG Chatbot Specification (Global)
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
  - .claude/commands/sp.adr.md: ⚠ pending
  - .claude/commands/sp.analyze.md: ⚠ pending
  - .claude/commands/sp.checklist.md: ⚠ pending
  - .claude/commands/sp.clarify.md: ⚠ pending
  - .claude/commands/sp.constitution.md: ⚠ pending
  - .claude/commands/sp.git.commit_pr.md: ⚠ pending
  - .claude/commands/sp.implement.md: ⚠ pending
  - .claude/commands/sp.phr.md: ⚠ pending
  - .claude/commands/sp.plan.md: ⚠ pending
  - .claude/commands/sp.specify.md: ⚠ pending
  - .claude/commands/sp.tasks.md: ⚠ pending
  - .specify/memory/constitution.md: ✅ updated
Follow-up TODOs: TODO(RATIFICATION_DATE): Confirm original ratification date if available.
-->
# AI-Driven Technical Book with RAG Chatbot Constitution

## Core Principles

### I. AI-Driven Development
The development process for this project will be primarily AI-driven, leveraging Spec-Kit Plus and Claude Code for both content generation (book chapters) and code implementation (chatbot features, Docusaurus setup). This approach ensures consistency, accelerates development, and embodies the project's core experimental nature.

### II. Modular Content Generation
CREATE CONTENT OF THE BOOK ACCORDING TO THE BOOK NAME NOT PROJECT NAME AND DON'T GO OUT OF THE BOX. The technical book content will be generated modularly, on a chapter-by-chapter basis. Each chapter will have its own specification, plan, and tasks, allowing for iterative development and review. This modularity ensures manageable scope and focused content creation.

### III. Docusaurus & FastAPI Architecture
The project's architecture is bifurcated: Docusaurus will serve as the frontend for the technical book and documentation, providing static site generation capabilities. FastAPI, a Python web framework, will power the backend for the Retrieval-Augmented Generation (RAG) chatbot, handling AI logic, database interactions, and API endpoints.

### IV. Vector & Relational Database Usage
Qdrant Cloud (Free Tier) will be utilized as the vector database for efficient storage and retrieval of document embeddings, crucial for the RAG chatbot's knowledge base. Neon Serverless Postgres will serve as the relational database for managing chat history and other structured data associated with the chatbot.

### V. Deployment Strategy
The Docusaurus website will be deployed to GitHub Pages for reliable, cost-effective hosting and continuous deployment via GitHub Actions. The FastAPI backend for the RAG chatbot will be deployed on a suitable platform such as Vercel or Render, chosen for its scalability, ease of deployment, and compatibility with Python applications.

### VI. Chatbot Functionality
The RAG chatbot will be seamlessly embedded as a floating widget across all Docusaurus pages. Its core functionality includes answering general questions about the book's content and providing specific answers based on user-highlighted text. An essential component is an indexing script/endpoint responsible for processing all markdown files within the `/docs` directory and populating the Qdrant vector database to keep the chatbot's knowledge base up-to-date.

## Global Project Setup Plan

1.  Initialize a new Docusaurus project using the 'classic' template.
2.  Configure the `docusaurus.config.js` and `sidebars.js` files to accommodate three chapters.
3.  Scaffold the FastAPI backend for the RAG chatbot.
4.  Implement the RAG chatbot's core logic, including database connections and API endpoints.
5.  Develop the chatbot React component and embed it into the Docusaurus theme.
6.  Set up the GitHub Actions workflow for deployment to GitHub Pages.

## RAG Chatbot Specification (Global)

- The chatbot will be a floating widget on all pages.
- It will use a FastAPI backend, Qdrant for vector storage, and Neon for chat history.
- The chatbot must be able to answer general questions about the book and specific questions about user-highlighted text.
- An indexing script/endpoint must be created to process all markdown files in the `/docs` directory and populate the Qdrant database.

## Governance

This Constitution supersedes all other project practices. Amendments require thorough documentation, explicit approval from core contributors, and a clear migration plan for any affected systems or guidelines. Compliance with these principles will be a mandatory aspect of all code reviews and architectural discussions.

**Version**: 1.0.0 | **Ratified**: 2025-11-30 | **Last Amended**: 2025-11-30
