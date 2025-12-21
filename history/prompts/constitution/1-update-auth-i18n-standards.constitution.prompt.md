---
id: 1
title: "Update Auth and I18n Standards"
stage: constitution
date_iso: 2025-12-20
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: claude
command: "/sp.constitution"
labels: ["constitution", "authentication", "i18n", "sdc"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
---

# Prompt Text

```
/sp.constitution Please update the project constitution to include the following new standards and architectural decisions:

1. **Authentication Standard**:
   - Implement **Better Auth** as the primary authentication framework.
   - Requirement: Support for Email/Password and Social Login (GitHub/Google).
   - Session Management: Better Auth should handle cross-domain sessions (if applicable).
   - Backend Integration: Since we use FastAPI (Python), define how Better Auth (Node-based) will communicate/validate tokens with the Python backend.

2. **Internationalization (i18n)**:
   - Add support for Multi-language (English and Urdu).
   - Standard: Use Docusaurus's built-in i18n support for the frontend.
   - Translation Logic: English is the primary source; Urdu is the target language.

3. **SDC (Specification Driven Development) Workflow**:
   - For these new features, follow a modular approach.
   - Do NOT overwrite the core `spec.md`. Instead, create a new `auth_spec.md` and `i18n_spec.md`.
   - Each major feature must have its own `plan.md` and `tasks.md` before implementation.

Please reflect these changes in the 'Tech Stack' and 'Development Standards' sections of the constitution.md.
```

# Response Text

Updated the project constitution to include new standards for authentication, internationalization, and SDC workflow. Added sections VIII (Authentication Standard), IX (Internationalization Standard), and X (Specification Driven Development Workflow). Updated the Technology Stack Requirements to include Better Auth and i18n technologies. Incremented version from 1.1.0 to 1.2.0.

# Outcome

Successfully updated the constitution with new authentication and i18n standards while maintaining existing principles. The changes support the project's evolution while preserving the core architecture and quality standards.

# Evaluation

The constitution now properly reflects the new architectural decisions for authentication using Better Auth, internationalization support for English and Urdu, and the modular SDC workflow approach. The version has been incremented appropriately, and all changes are documented in the sync impact report.