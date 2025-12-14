# ADR-1: Frontend Technology Stack for Physical AI & Humanoid Robotics Course

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-12-14
- **Feature:** Physical AI & Humanoid Robotics Course
- **Context:** Need to build a static site for a 12-week educational course with 6 modules and 36 chapters, requiring premium UI/UX, custom animations, and structured content hierarchy.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

Use Docusaurus-based frontend stack for the Physical AI & Humanoid Robotics course website:
- Framework: Docusaurus 3.9.2 (static site generation)
- Language: TypeScript with React
- Styling: Tailwind CSS + custom CSS
- Animation: Framer Motion
- Deployment: Static hosting compatible

## Consequences

### Positive

- Docusaurus provides excellent documentation site features out of the box
- Built-in search, versioning, and sidebar navigation capabilities
- Strong SEO capabilities with static site generation
- React + TypeScript provides good developer experience and type safety
- Tailwind CSS enables rapid UI development with consistent styling
- Framer Motion provides smooth, performant animations for premium UX
- Large ecosystem and community support
- Good performance with optimized static assets

### Negative

- Learning curve for Docusaurus-specific conventions
- Potential limitations in customization compared to fully custom React app
- Dependency on Docusaurus release cycle for updates
- May require workarounds for non-standard layouts
- Larger bundle size due to React and additional libraries

## Alternatives Considered

Alternative Stack A: Next.js + Tailwind CSS + Framer Motion
- Why rejected: Would require more custom implementation of documentation features that Docusaurus provides out of the box

Alternative Stack B: Custom React + Vite + Static Generation
- Why rejected: Would require significant implementation of navigation, search, and documentation features that Docusaurus provides

Alternative Stack C: Static site generator (Jekyll/Hugo)
- Why rejected: Less interactive capabilities, limited animation support, not JavaScript-focused for the target audience

## References

- Feature Spec: specs/physicalai-humanoid-robotics/spec.md
- Implementation Plan: specs/physicalai-humanoid-robotics/plan.md
- Related ADRs: None
- Evaluator Evidence: Initial project setup and requirements analysis