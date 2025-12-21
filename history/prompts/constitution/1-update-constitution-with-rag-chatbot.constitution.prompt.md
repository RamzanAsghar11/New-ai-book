---
id: 1
title: "Update constitution with RAG Chatbot Architecture"
stage: "constitution"
date_iso: "2025-12-14"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "none"
branch: "main"
user: "ramzan"
command: "/sp.constitution"
labels: ["constitution", "rag-chatbot", "governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - .specify/memory/constitution.md
tests_yaml: |
  - none
---

# Update constitution with RAG Chatbot Architecture

## User Prompt
```
You are updating an EXISTING constitution.md file for the
"PhysicalAI & Humanoid Robotics" textbook website.

DO NOT rewrite or remove existing principles.
ONLY extend the constitution by ADDING new feature where required.

Goal:
Add a new, non-breaking, production-grade RAG Chatbot system to the project,
fully compliant with Spec-Driven Development.

Follow these rules strictly:

────────────────────────────────────────
CONSTITUTION UPDATE REQUIREMENTS
────────────────────────────────────────

1. Preserve all existing sections, wording, principles, and versioning.
2. Append new sections ONLY where architecturally appropriate.
3. The chatbot must be treated as an ADDITIVE system, not a core dependency.
4. The website must continue to build and run even if the chatbot backend is offline.

────────────────────────────────────────
NEW SYSTEM: RAG CHATBOT (MANDATORY)
────────────────────────────────────────

Add a new top-level section titled:

## VII. RAG Chatbot Architecture & Governance

This section must define the following NON-NEGOTIABLE principles:

### A. System Isolation & Safety
- All RAG chatbot code MUST live inside a `/backend` folder of this existing project.
- No backend code may leak into Docusaurus build or runtime.
- The frontend must communicate ONLY via HTTP API.
- Failure of the chatbot must NEVER break the website.

### B. Approved Backend Stack (STRICT)
- FastAPI for backend API
- Qdrant as the ONLY vector database
- Cohere embedding model for vector generation
- OpenAI Agents SDK for final response synthesis
- Python virtual environment required
- Environment variables ONLY via `.env` file
- No hardcoded secrets, URLs, or keys anywhere

### C. Knowledge & Retrieval Constraints
- Chatbot knowledge source = website content ONLY
- Data ingestion must be deterministic and reproducible
- No hallucinations outside indexed website content
- Retrieval must precede response generation (RAG is mandatory)
- If an answer is not found, the bot must say it clearly

### D. Frontend Chatbot Integration
- Chatbot UI must appear as a floating widget on the bottom-right
- Frontend must use ChatKit for chat UI
- Styling must adapt to the website theme (light/dark compatible)
- UI must be non-blocking, lazy-loaded, and performance-safe
- No global CSS pollution allowed

### E. API & Configuration Discipline
- All required values (API keys, Qdrant URL, collection name, model names, ports)
  must be requested explicitly and written to `.env`
- No manual user setup after implementation
- Backend must auto-validate configuration at startup
- Clear error messages for misconfiguration

### F. Quality & Reliability Standards
- Zero runtime errors
- Zero uncaught exceptions
- All APIs must be typed and validated
- Backend must start cleanly with FastAPI
- Frontend must handle backend downtime gracefully
- All errors must be fixed, not documented

### G. Development Workflow (Spec-Driven)
- RAG chatbot must have its OWN:
  - spec.md
  - plan.md
  - tasks.md
- Implementation is forbidden before spec & plan are approved
- Any ambiguity must default to safety, simplicity, and determinism

────────────────────────────────────────
ENFORCEMENT
────────────────────────────────────────

- Existing Docusaurus principles remain supreme.
- The chatbot is an enhancement, not a requirement.
- Any implementation violating these rules must be rejected.
- This constitution update authorizes RAG chatbot development ONLY under these constraints.
```

## Response Summary
Updated the existing constitution file at `.specify/memory/constitution.md` to include the new "VII. RAG Chatbot Architecture & Governance" section as required. The update preserved all existing principles and added the seven subsections (A-G) with their specific requirements. The version was incremented from 1.0.0 to 1.1.0 to reflect this minor update. The change maintains the additive nature of the chatbot system, ensuring it doesn't break existing website functionality.

## Outcome
The constitution file now includes comprehensive governance for the RAG chatbot system while preserving all existing Docusaurus-first architecture principles.