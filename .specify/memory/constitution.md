<!-- SYNC IMPACT REPORT:
Version change: 1.0.0 → 1.0.0 (initial creation)
Modified principles: None (new file)
Added sections: All sections (new file)
Removed sections: None
Templates requiring updates: ✅ None (this is the initial file)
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

**Version**: 1.0.0 | **Ratified**: 2025-12-14 | **Last Amended**: 2025-12-14