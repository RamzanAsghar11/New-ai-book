---
id: 1
title: "Create Project Constitution"
stage: "constitution"
date: "2025-12-14"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "none"
branch: "main"
user: "ramzan"
command: "/sp.constitution"
labels: ["constitution", "setup", "governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files: []
tests: []
---

# Create Project Constitution

## User Input
```
Create a strict, unambiguous `constitution.md` for a production-ready textbook website project named:

"PhysicalAI & Humanoid Robotics"

The project is a COMPLETE COURSE WEBSITE built using:
- Docusaurus (latest stable version)
- React
- TypeScript
- Modern CSS / Tailwind (if required)
- Animation libraries (Framer Motion or CSS animations)

IMPORTANT:
You MUST use the Context7 MCP server to read and rely on OFFICIAL Docusaurus documentation.
No assumptions or outdated knowledge are allowed.
All rules must align with what Context7 reports from the docusaurus docs.

========================
CORE PROJECT GOALS
========================

1. The website is an educational textbook + course platform.
2. Total course duration: 3 months (12 weeks).
3. The course contains EXACTLY:
   - 6 Modules
   - Each Module contains EXACTLY 6 Chapters
4. Each module duration is 1–2 weeks.
5. The sidebar MUST reflect:
   - Module → Chapters hierarchy
6. Content structure must be scalable and future-proof.

========================
Docusaurus RULES
========================

1. DO NOT use the default Docusaurus homepage template.
2. The homepage must be:
   - Fully custom
   - Visually modern
   - Animated
   - Designed for a textbook/course brand
3. Disable or replace any default boilerplate UI that comes with Docusaurus.
4. Sidebar configuration must be explicitly controlled and predictable.
5. Markdown and MDX usage must be consistent and error-free.
6. All configuration must follow patterns validated by the official Docusaurus documentation read via Context7.

========================
UI / UX & ANIMATION RULES
========================

1. The UI must look:
   - Premium
   - Clean
   - Educational
   - Futuristic (aligned with Physical AI & Humanoid Robotics theme)
2. Animations must be:
   - Smooth
   - Non-blocking
   - Performance-safe
3. Allowed:
   - Framer Motion
   - CSS keyframe animations
4. Not allowed:
   - Over-animation
   - Janky transitions
   - Heavy libraries that hurt performance

========================
ENGINEERING QUALITY RULES
========================

1. The website MUST run without errors:
   - No build errors
   - No runtime errors
   - No console warnings
2. All imports must be valid.
3. No unused components, files, or configs.
4. Strict TypeScript correctness.
5. Clean folder structure.
6. Clear separation between:
   - Content
   - UI components
   - Configuration
7. All commands (`npm run start`, `npm run build`) must succeed.

========================
SPEC-DRIVEN WORKFLOW RULES
========================

1. This constitution is the highest authority.
2. Implementation MUST strictly follow this constitution.
3. If ambiguity exists:
   - The safer, simpler, more deterministic choice wins.
4. No assumptions outside this document.
5. No silent deviations.
6. Any future changes must respect this constitution unless explicitly updated.

========================
FORBIDDEN ACTIONS
========================

1. Do NOT introduce features not required by the course.
2. Do NOT use default Docusaurus landing layouts.
3. Do NOT hardcode hacks to silence errors.
4. Do NOT leave TODOs or unfinished sections.
5. Do NOT break sidebar consistency.
6. Do NOT ignore Context7 documentation findings.

========================
EXPECTED OUTCOME
========================

A production-ready, animated, beautiful textbook website for
"PhysicalAI & Humanoid Robotics"
that runs cleanly, scales well, and follows strict spec-driven discipline.

Write the constitution in a formal, authoritative tone.
Be precise.
Be enforceable.
Avoid implementation details — focus on rules and constraints.
```

## Response Summary
Created a comprehensive constitution for the "PhysicalAI & Humanoid Robotics" textbook website project. The constitution includes:

- Core principles focusing on Docusaurus-first architecture, custom homepage mandate, structured content hierarchy, animation quality standards, premium UI/UX, and engineering excellence
- Technology stack requirements aligned with the specified tools (Docusaurus, React, TypeScript, Framer Motion, etc.)
- Content structure requirements matching the 6 modules × 6 chapters format
- Development workflow guidelines emphasizing compliance with the constitution
- Quality standards ensuring error-free operation and proper build processes

The constitution serves as the highest authority for the project and all future development decisions must comply with its principles.

## Outcome
Successfully created the project constitution file at `.specify/memory/constitution.md` with all the required principles and constraints as specified by the user.