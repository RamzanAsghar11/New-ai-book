---
id: 11
title: Create Fix I18n Standardize Spec
stage: spec
date: 2025-12-23
surface: agent
model: claude-sonnet-4-5-20250929
feature: fix-i18n-standardize
branch: 003-fix-i18n-standardize
user: ramzan
command: /sp.specify
labels: [spec, i18n, translation, urdu, standardization]
links:
  spec: specs/003-fix-i18n-standardize/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/003-fix-i18n-standardize/spec.md
tests:
---

## Prompt

```text
You are generating a spec.md to FIX and STANDARDIZE Internationalization (i18n) for the PhysicalAI & Humanoid Robotics textbook website.

CURRENT PROJECT REALITY (MUST BE RESPECTED):
- This is a monorepo-style project
- Backend RAG chatbot exists in /backend (FastAPI + Qdrant)
- Frontend Docusaurus website exists in:
  /physicalai-robotics-course
- Only the Docusaurus frontend is in scope for this spec
- Backend code must NOT be modified

CURRENT PROBLEM STATEMENT:
- Urdu language is enabled but causes "Page Not Found" errors
- Translation structure is inconsistent and partially implemented
- Incorrect i18n approach is being used
- Claude previously generated fragile translation patterns

ROOT CAUSE (AUTHORITATIVE):
- Docusaurus i18n mode selection is incorrect
- Suffix-based translation (.ur.md) is NOT allowed
- Folder-based Docusaurus i18n is REQUIRED

SPEC OBJECTIVE:
Define a clear, enforceable specification to:
- Fix i18n routing
- Correct folder structure
- Enable stable English → Urdu translation
- Eliminate all "Page Not Found" issues
- Maintain English as the source of truth

NON-NEGOTIABLE TECHNICAL DECISIONS:
1. ONLY Docusaurus native folder-based i18n is allowed
2. Translation MUST use:
   i18n/ur/docusaurus-plugin-content-docs/current/
3. Suffix-based files (.ur.md) are FORBIDDEN
4. Sidebar IDs MUST remain identical across languages
5. Missing Urdu content MUST fallback to English
6. URL routing MUST follow:
   - /en/... (default)
   - /ur/... (Urdu)
7. Language switching MUST be manual via UI
8. Backend RAG chatbot code MUST NOT be modified

REQUIRED STRUCTURAL OUTCOME:
- English docs remain in:
  /physicalai-robotics-course/docs
- Urdu docs MUST mirror the exact structure inside:
  /physicalai-robotics-course/i18n/ur/docusaurus-plugin-content-docs/current/
- Every English doc MUST have a corresponding Urdu file (content may be placeholder initially)

RAG CHATBOT LANGUAGE BEHAVIOR (FRONTEND ONLY):
- Chatbot must detect selected site language
- Responses must match UI language (English or Urdu)
- Retrieval must remain faithful to original English content
- No hallucinated or free translations allowed

OUT OF SCOPE:
- Backend refactors
- Authentication
- Auto-translation
- External i18n plugins
- Runtime translators
- SEO optimizations beyond locale routing

ACCEPTANCE CRITERIA:
- No "Page Not Found" on /ur routes
- Sidebar works identically in both languages
- Navbar, homepage, and labels respect selected locale
- English content remains canonical
- Urdu works as optional secondary language

CONSTRAINTS:
- No implementation steps
- No code
- No configuration snippets
- Spec only (WHAT, not HOW)

TONE & FORMAT:
- Clear
- Enforceable
- Technical but concise
- Suitable for Claude Code execution

Return ONLY a complete spec.md file.
```

## Response snapshot

Created a complete spec.md file for fixing and standardizing Internationalization (i18n) that follows the SpecKit format. The spec includes all required sections: user scenarios & testing with prioritized user stories, functional requirements aligned with the technical constraints, and measurable success criteria. The spec addresses the key issues identified in the problem statement: eliminating "Page Not Found" errors, correcting the folder structure to use Docusaurus native folder-based i18n, ensuring stable English to Urdu translation, and maintaining English as the source of truth.

## Outcome

- ✅ Impact: Created complete spec for i18n fix and standardization feature
- 🧪 Tests: none
- 📁 Files: 1 created (specs/003-fix-i18n-standardize/spec.md)
- 🔁 Next prompts: Plan and implement the i18n fix based on this spec
- 🧠 Reflection: Successfully created a comprehensive spec that aligns with technical requirements

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A