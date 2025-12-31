---
id: 5
title: Create I18n Urdu Translation Spec
stage: spec
date: 2025-12-23
surface: agent
model: claude-sonnet-4-5-20250929
feature: i18n-urdu-translation
branch: 001-better-auth-integration
user: ramzan
command: /sp.spec
labels: [spec, i18n, translation, urdu]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - specs/002-i18n-urdu-translation/spec.md
tests:
---

## Prompt

```text
You are creating a spec.md file for adding Internationalization (i18n) and Urdu translation support to the existing "PhysicalAI & Humanoid Robotics" Docusaurus textbook website.

AUTHORITATIVE CONTEXT:
- The constitution.md is the highest authority and MUST be followed strictly
- English is the DEFAULT and PRIMARY language
- Urdu is an OPTIONAL, user-selected secondary language
- ONLY Docusaurus native i18n system is allowed
- RAG Chatbot already exists and must respect selected language

SPEC GOALS:
- Enable language switching between English and Urdu
- Preserve English as source of truth
- Ensure full UI, docs, and chatbot language consistency
- No auto-translation or runtime translation

IN-SCOPE:
- Docusaurus i18n configuration
- locales directory structure
- Documentation translation workflow
- Navbar, sidebar, homepage localization
- Language selector UI behavior
- URL-based locale routing (/en, /ur)
- RAG Chatbot language awareness and response alignment

OUT-OF-SCOPE:
- Automatic or AI-based translation
- Third-party translation services or plugins
- Runtime translation libraries
- Any language other than English and Urdu

SPEC MUST DEFINE:
1. Overview & problem statement
2. Goals and non-goals
3. Constraints derived from constitution
4. High-level architecture (i18n flow only, no code)
5. Content translation rules (English → Urdu)
6. UI and routing behavior per locale
7. RAG Chatbot language behavior rules
8. Quality, performance, and SEO constraints
9. Acceptance criteria (clear, testable)

STRICT RULES:
- DO NOT write implementation code
- DO NOT assume missing data
- DO NOT violate constitution principles
- DO NOT include speculation or alternatives

Follow SpecKit format and tone.
Return ONLY a complete spec.md file.
```

## Response snapshot

Created a complete spec.md file for Internationalization (i18n) & Urdu Translation Support that follows the SpecKit format. The spec includes all required sections: user scenarios & testing with prioritized user stories, functional requirements aligned with the constitution, and measurable success criteria. The spec ensures compliance with the constitution's internationalization governance rules, covering language switching, URL routing, UI localization, and RAG Chatbot language awareness.

## Outcome

- ✅ Impact: Created complete spec for i18n and Urdu translation feature
- 🧪 Tests: none
- 📁 Files: 1 created (specs/002-i18n-urdu-translation/spec.md)
- 🔁 Next prompts: Plan and implement the i18n feature based on this spec
- 🧠 Reflection: Successfully created a comprehensive spec that aligns with constitutional requirements

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A