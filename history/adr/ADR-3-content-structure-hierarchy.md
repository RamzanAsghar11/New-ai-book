# ADR-3: Content Structure and Navigation Hierarchy for Physical AI & Humanoid Robotics Course

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-12-14
- **Feature:** Physical AI & Humanoid Robotics Course
- **Context:** Need to organize educational content in a structured, navigable format that supports a 12-week curriculum with 6 modules and 36 chapters, following the constitution's requirement for a strict 6-module, 6-chapter-per-module structure.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

Implement a strict hierarchical content structure with:
- Organization: 6 modules × 6 chapters (36 total chapters)
- Navigation: Collapsible sidebar with module/chapter hierarchy
- Progression: Linear navigation with next/previous chapter links
- Structure: Docusaurus docs directory with module subdirectories
- Metadata: Clear learning objectives and progression indicators

## Consequences

### Positive

- Clear, predictable content organization that students can follow
- Easy navigation and progress tracking through the course
- Scalable structure that accommodates the full 12-week curriculum
- Consistent user experience across all modules and chapters
- Supports both student learning journey and educator management
- Compliant with project constitution requirements
- SEO-friendly URL structure with clear hierarchy

### Negative

- Rigid structure may not accommodate different learning styles
- Potential navigation complexity as content grows
- Fixed structure limits flexibility in content reorganization
- May require additional tooling for progress tracking
- Could feel restrictive for advanced learners who want to jump around

## Alternatives Considered

Alternative A: Flat content structure with tags/categories
- Why rejected: Would not meet constitution requirement for 6×6 hierarchy, harder to follow structured curriculum

Alternative B: Topic-based clustering (not module/chapter)
- Why rejected: Doesn't align with specified 12-week course structure, harder to track progress

Alternative C: Skill-tree style navigation
- Why rejected: More complex to implement, doesn't match traditional course structure expectations

## References

- Feature Spec: specs/physicalai-humanoid-robotics/spec.md
- Implementation Plan: specs/physicalai-humanoid-robotics/plan.md
- Related ADRs: ADR-1 (Frontend Technology Stack)
- Evaluator Evidence: Initial project setup and requirements analysis