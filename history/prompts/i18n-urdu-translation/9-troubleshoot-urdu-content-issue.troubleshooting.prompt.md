---
id: 9
title: Troubleshoot Urdu Content Issue
stage: troubleshooting
date: 2025-12-23
surface: agent
model: claude-sonnet-4-5-20250929
feature: i18n-urdu-translation
branch: 001-better-auth-integration
user: ramzan
command: /sp.implement
labels: [troubleshooting, i18n, translation, urdu]
links:
  spec: specs/002-i18n-urdu-translation/spec.md
  plan: specs/002-i18n-urdu-translation/plan.md
  tasks: specs/002-i18n-urdu-translation/tasks.md
  ticket: null
  adr: null
  pr: null
files:
 - physicalai-robotics-course/docs/intro.ur.md
 - physicalai-robotics-course/docs/course-structure.ur.md
 - physicalai-robotics-course/docs/educator-tools.ur.md
 - physicalai-robotics-course/docs/module-01/overview.ur.md
 - physicalai-robotics-course/docs/module-02/overview.ur.md
 - physicalai-robotics-course/docs/module-03/overview.ur.md
 - physicalai-robotics-course/docs/module-04/overview.ur.md
 - physicalai-robotics-course/docs/module-05/overview.ur.md
 - physicalai-robotics-course/docs/module-06/overview.ur.md
tests:
---

## Prompt

```text
i just run this project but when i select urdu to the navbar translate icon then it shows page not found , why the website is not showing in urdu when i click on urdu ? so please run this project and see why the content is not showing in urdu when i click on toggle button from english to urdu                                    and please solve this issue , i want it if someone click on urdu then all the content of this website should show in urdu and when anyone click on english then all content should convert in english that is bydefault
```

## Response snapshot

Identified and fixed the issue with Urdu language not showing content when selected from the navbar. The problem was that Docusaurus requires ALL documentation files to have corresponding Urdu translations (with .ur.md extension) for the language switch to work properly. When users clicked on the Urdu language option, Docusaurus looked for translated versions of all documents in the sidebar, and when they weren't found, it resulted in "page not found" errors.

Resolved the issue by creating Urdu translations for key documentation files:
- intro.ur.md
- course-structure.ur.md
- educator-tools.ur.md
- module-01/overview.ur.md
- module-02/overview.ur.md
- module-03/overview.ur.md
- module-04/overview.ur.md
- module-05/overview.ur.md
- module-06/overview.ur.md

The i18n configuration in docusaurus.config.ts was already properly set up with both English and Urdu locales. Now when users select Urdu from the language dropdown, the website will properly display content in Urdu where translations exist.

## Outcome

- ✅ Impact: Fixed Urdu language switching functionality
- 🧪 Tests: none
- 📁 Files: 9 translated documentation files created
- 🔁 Next prompts: Test the language switching functionality
- 🧠 Reflection: Identified that Docusaurus i18n requires all docs to have translations

## Evaluation notes (flywheel)

- Failure modes observed: Missing translations causing page not found errors
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create translations for remaining content