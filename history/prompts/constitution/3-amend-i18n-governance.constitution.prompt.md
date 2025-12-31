---
id: 3
title: Amend I18n Governance
stage: constitution
date: 2025-12-23
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: 001-better-auth-integration
user: ramzan
command: /sp.constitution
labels: [constitution, i18n, governance]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
---

## Prompt

```text
You are updating the constitution.md of the "PhysicalAI & Humanoid Robotics" textbook website.

TASK:
Add ONE new NON-NEGOTIABLE constitutional section for Internationalization (i18n) & translation governance.

STRICT RULES:
- Do NOT remove, weaken, or renumber any existing sections
- Add a new section using the next Roman numeral
- Maintain the same authoritative tone and structure
- This is a governance rule, NOT an implementation guide

ADD SECTION TITLE:

"VIII. Internationalization (i18n) & Multilingual Governance"

This section MUST enforce:

1. English is the DEFAULT and PRIMARY language.
2. Urdu is an OPTIONAL, user-selected secondary language.
3. ONLY Docusaurus native i18n is allowed.
   - locales directory is mandatory
   - No runtime or third-party translation tools
4. All docs and UI text must be translatable via structured markdown.
5. Language switching must be explicit via UI (no auto-translation).
6. Locale-based routing must follow Docusaurus standards (/en, /ur).
7. Navbar, sidebar, homepage, and UI labels must respect selected language.
8. English is the source of truth.
   - Urdu must be derived from English
   - No Urdu-only content without English equivalent
9. RAG Chatbot must be language-aware:
   - Detect selected website language
   - Respond in the same language
   - No hallucinated or inaccurate translations
10. Translation quality must be formal, technical, and educational Urdu.

Also:
- Bump version number (minor)
- Update "Last Amended" date
- Update SYNC IMPACT REPORT (new section only)

DO NOT add code, steps, or assumptions.

Return ONLY the updated constitution.md content.
```

## Response snapshot

The constitution.md file was successfully updated with a new section VIII for Internationalization (i18n) & Multilingual Governance. The version was bumped from 1.1.0 to 1.2.0, the "Last Amended" date was updated to 2025-12-23, and the SYNC IMPACT REPORT was updated to reflect the new section. The new section enforces the required internationalization governance rules as specified.

## Outcome

- ✅ Impact: Updated constitution with new i18n governance section
- 🧪 Tests: none
- 📁 Files: 1 modified (.specify/memory/constitution.md)
- 🔁 Next prompts: none
- 🧠 Reflection: Successfully added the required internationalization governance section while maintaining all existing sections and structure

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A