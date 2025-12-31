<!-- SYNC IMPACT REPORT:
Version change: 1.1.0 → 1.2.0 (minor update - new section added)
Modified principles: None (preserved existing)
Added sections: VIII. Internationalization (i18n) & Multilingual Governance
Removed sections: None
Templates requiring updates: ⚠ pending (templates may need updates to reference new i18n principles)
Follow-up TODOs: None
-->

# PhysicalAI & Humanoid Robotics Constitution

## Core Principles

### I. Docusaurus-First Architecture
Every feature must be built using the official Docusaurus patterns and APIs. All configurations must follow Docusaurus documentation as verified by Context7 MCP server. No custom workarounds or hacks that bypass Docusaurus conventions are allowed. This ensures maintainability and compatibility with the framework.

### II. Custom Homepage Mandate
The default Docusaurus homepage template must be completely replaced with a custom, animated, premium-quality homepage. The homepage must be implemented as `src/pages/index.js` or equivalent custom page with modern animations using Framer Motion or CSS keyframe animations. No default boilerplate UI from Docusaurus should be visible.

### III. Structured Content Hierarchy (NON-NEGOTIABLE)
The course content must follow a strict 6-module, 6-chapter-per-module structure. The sidebar configuration must reflect this hierarchy exactly: Module → Chapters. This structure must be implemented in `sidebars.js` with explicit category definitions matching the course outline. All content must be organized under this predictable hierarchy.

### IV. Animation Quality Standards
All animations must be smooth, performance-safe, and non-blocking. Only Framer Motion or CSS keyframe animations are permitted. No janky transitions or heavy libraries that hurt performance. Animations should enhance user experience without compromising site performance or accessibility.

### V. Educational Premium UI/UX
The UI must be premium, clean, educational, and futuristic aligned with Physical AI & Humanoid Robotics theme. All components must be responsive, accessible, and follow modern design principles. The interface must provide an exceptional learning experience suitable for a 3-month textbook course.

### VI. Engineering Quality Excellence
The website must run without any errors, warnings, or console issues. All imports must be valid, no unused components or files are allowed, strict TypeScript correctness required, clean folder structure mandatory, and all commands (`npm run start`, `npm run build`) must succeed without issues.

### VII. RAG Chatbot Architecture & Governance

#### A. System Isolation & Safety
- All RAG chatbot code MUST live inside a `/backend` folder of this existing project.
- No backend code may leak into Docusaurus build or runtime.
- The frontend must communicate ONLY via HTTP API.
- Failure of the chatbot must NEVER break the website.

#### B. Approved Backend Stack (STRICT)
- FastAPI for backend API
- Qdrant as the ONLY vector database
- Cohere embedding model for vector generation
- OpenAI Agents SDK for final response synthesis
- Python virtual environment required
- Environment variables ONLY via `.env` file
- No hardcoded secrets, URLs, or keys anywhere

#### C. Knowledge & Retrieval Constraints
- Chatbot knowledge source = website content ONLY
- Data ingestion must be deterministic and reproducible
- No hallucinations outside indexed website content
- Retrieval must precede response generation (RAG is mandatory)
- If an answer is not found, the bot must say it clearly

#### D. Frontend Chatbot Integration
- Chatbot UI must appear as a floating widget on the bottom-right
- Frontend must use ChatKit for chat UI
- Styling must adapt to the website theme (light/dark compatible)
- UI must be non-blocking, lazy-loaded, and performance-safe
- No global CSS pollution allowed

#### E. API & Configuration Discipline
- All required values (API keys, Qdrant URL, collection name, model names, ports)
  must be requested explicitly and written to `.env`
- No manual user setup after implementation
- Backend must auto-validate configuration at startup
- Clear error messages for misconfiguration

#### F. Quality & Reliability Standards
- Zero runtime errors
- Zero uncaught exceptions
- All APIs must be typed and validated
- Backend must start cleanly with FastAPI
- Frontend must handle backend downtime gracefully
- All errors must be fixed, not documented

#### G. Development Workflow (Spec-Driven)
- RAG chatbot must have its OWN:
  - spec.md
  - plan.md
  - tasks.md
- Implementation is forbidden before spec & plan are approved
- Any ambiguity must default to safety, simplicity, and determinism

### VIII. Internationalization (i18n) & Multilingual Governance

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

## Additional Constraints

### Technology Stack Requirements
- Docusaurus (latest stable version) as the primary framework
- React for all UI components
- TypeScript for all code with strict type checking
- Modern CSS / Tailwind for styling where required
- Framer Motion for complex animations
- CSS keyframe animations for simple transitions
- Node.js for development and build processes

### Content Structure Requirements
- Total course duration: 3 months (12 weeks)
- Exactly 6 Modules
- Each Module contains exactly 6 Chapters
- Each module duration: 1–2 weeks
- Sidebar must reflect Module → Chapters hierarchy
- Content structure must be scalable and future-proof
- All documentation files organized under `docs/` directory

### Performance and Quality Standards
- No build errors
- No runtime errors
- No console warnings
- All imports must be valid
- Strict TypeScript correctness
- Clean separation between content, UI components, and configuration
- All commands must succeed: `npm run start`, `npm run build`

## Development Workflow

### Implementation Discipline
- All implementation must strictly follow this constitution
- If ambiguity exists, the safer, simpler, more deterministic choice wins
- No assumptions outside this document
- No silent deviations
- Any future changes must respect this constitution unless explicitly updated

### Content Organization
- Documentation content in `docs/` directory
- Custom components in `src/components/`
- Custom pages in `src/pages/`
- Static assets in `static/`
- Custom CSS in `src/css/custom.css`
- Configuration in `docusaurus.config.js`
- Sidebar configuration in `sidebars.js`

### Quality Assurance
- All pages must load without errors
- All navigation must work correctly
- All animations must perform smoothly
- All content must be accessible
- All links must function properly
- The site must build successfully in production mode

## Governance

This constitution is the highest authority for the PhysicalAI & Humanoid Robotics textbook website project. All development, design, and architectural decisions must comply with the principles and requirements outlined in this document. Any amendments to this constitution require explicit documentation, approval from project stakeholders, and a migration plan for existing code. All pull requests and code reviews must verify compliance with these principles. Complexity must be justified with clear reasoning and alternatives considered. Use this constitution as the primary guidance for all development decisions.

**Version**: 1.2.0 | **Ratified**: 2025-12-14 | **Last Amended**: 2025-12-23