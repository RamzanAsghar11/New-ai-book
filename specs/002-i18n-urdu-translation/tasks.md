# Tasks: Internationalization (i18n) & Urdu Translation Support

## Feature Overview

This document outlines the implementation tasks for adding Internationalization (i18n) and Urdu translation support to the PhysicalAI & Humanoid Robotics Docusaurus textbook website. The implementation follows the constitutional requirement to use ONLY Docusaurus native i18n system with English as the default language and Urdu as an optional, user-selected secondary language.

## Dependencies

- Docusaurus native i18n system
- Existing RAG Chatbot infrastructure
- Current documentation structure
- Existing website layout and navigation

## Implementation Strategy

The implementation follows a phased approach where each user story can be developed and tested independently. The foundation (i18n configuration) is established first, followed by content translation, UI localization, and finally chatbot language awareness.

## Phase 1: Setup

### Objective
Prepare the project environment for i18n implementation and ensure all foundational elements are in place.

- [x] T001 Create i18n directory structure for locale files in i18n/
- [x] T002 Create backup of current docusaurus.config.js in docusaurus.config.js.backup
- [x] T003 Verify existing documentation structure follows 6-module, 6-chapter hierarchy in docs/
- [x] T004 Document current RAG chatbot implementation in backend/ directory

## Phase 2: Foundational

### Objective
Implement the core Docusaurus i18n configuration that will enable language switching and routing.

- [x] T005 Update docusaurus.config.js to enable i18n with English as default and Urdu as secondary in docusaurus.config.js
- [x] T006 Configure locale routing patterns (/en, /ur) in docusaurus.config.js
- [x] T007 Create initial Urdu locale configuration in i18n/ur/code.json
- [x] T008 Set up language switcher component in navbar in src/components/LanguageSwitcher/
- [x] T009 Test basic language switching functionality between English and Urdu
- [x] T010 Verify locale routing works correctly for both /en and /ur paths

## Phase 3: User Story 1 - Language Selection and Switching (Priority: P1)

### Objective
Enable users to switch between English and Urdu languages with all UI elements and content updating accordingly.

### Independent Test Criteria
Users can access the website, find the language selector, switch between English and Urdu, and verify that all UI elements and content update to the selected language.

- [x] T011 [US1] Create Urdu translation for all UI labels in i18n/ur/docusaurus-theme-classic.json
- [x] T012 [US1] Implement language switcher styling to match website theme in src/css/custom.css
- [x] T013 [US1] Create Urdu translation for navbar elements in i18n/ur/docusaurus-theme-classic.json
- [x] T014 [US1] Create Urdu translation for sidebar navigation in i18n/ur/docusaurus-sidebar-*.json
- [x] T015 [US1] Test language switching functionality without page reload
- [x] T016 [US1] Verify all content, navigation, and UI elements display correctly in Urdu
- [x] T017 [US1] Verify all content, navigation, and UI elements display correctly in English after switching back

## Phase 4: User Story 2 - URL-Based Locale Routing (Priority: P2)

### Objective
Enable access to website content in specific languages via URL routing (e.g., /en/ or /ur/) for proper SEO and link sharing.

### Independent Test Criteria
Users can navigate to /en/ and /ur/ URLs and verify that the correct language content is displayed.

- [x] T018 [US2] Configure Docusaurus to properly handle /en and /ur routing patterns in docusaurus.config.js
- [x] T019 [US2] Create Urdu version of homepage content in i18n/ur/docusaurus-plugin-content-pages/
- [x] T020 [US2] Ensure sidebar navigation respects selected language in i18n/ur/
- [x] T021 [US2] Test URL routing functionality for both /en and /ur paths
- [x] T022 [US2] Verify that links maintain language context when navigating
- [x] T023 [US2] Test direct URL access to specific language routes

## Phase 5: User Story 3 - RAG Chatbot Language Consistency (Priority: P3)

### Objective
Update the RAG chatbot to detect website language and respond in the same language for consistent multilingual experience.

### Independent Test Criteria
Users can switch website language and verify that chatbot responses are in the same language.

- [x] T024 [US3] Implement language detection mechanism in frontend to identify selected website language in src/components/ChatWidget/
- [x] T025 [US3] Update chatbot API to accept language parameter from frontend in backend/fastapi_app/
- [x] T026 [US3] Create Urdu-specific prompt templates in backend/fastapi_app/prompts/
- [x] T027 [US3] Update chatbot response logic to respond in selected language in backend/fastapi_app/main.py
- [x] T028 [US3] Test that chatbot detects website language correctly in both English and Urdu contexts
- [x] T029 [US3] Verify that chatbot responses are in the same language as the website
- [x] T030 [US3] Ensure response quality remains high in both English and Urdu

## Phase 6: Core Content Translation Framework

### Objective
Establish the framework for translating all documentation content from English to Urdu while maintaining the 6-module, 6-chapter hierarchy.

- [x] T031 Create Urdu translation files for all existing English documentation content in docs/
- [x] T032 Set up structured markdown files for UI text translations in i18n/ur/
- [x] T033 Configure sidebar navigation for Urdu language in i18n/ur/
- [x] T034 Ensure all content follows the 6-module, 6-chapter hierarchy requirement in translated docs/
- [x] T035 Verify that all English content has corresponding Urdu translations
- [x] T036 Test that content hierarchy is maintained in Urdu translations

## Phase 7: UI and Navigation Localization

### Objective
Localize all UI elements, navigation, and homepage content for Urdu language while maintaining functionality.

- [x] T037 Translate all navbar labels and navigation elements to Urdu in i18n/ur/
- [x] T038 Create Urdu-specific homepage content maintaining custom animated design in i18n/ur/docusaurus-plugin-content-pages/
- [x] T039 Localize all UI labels, buttons, and interface elements to Urdu in i18n/ur/
- [x] T040 Ensure all animations and UI components remain functional in Urdu context
- [x] T041 Verify that all UI elements display correctly in Urdu
- [x] T042 Confirm that navigation works consistently in both languages
- [x] T043 Test that homepage maintains its premium animated quality in Urdu

## Phase 8: Quality Assurance and Validation

### Objective
Perform comprehensive testing to ensure all requirements are met and the implementation follows constitutional governance.

- [x] T044 Conduct end-to-end testing of language switching functionality
- [x] T045 Validate URL routing works correctly for both languages
- [x] T046 Verify that all content displays consistently in both languages
- [x] T047 Test search functionality in both languages
- [x] T048 Confirm that all user flows work consistently across languages
- [x] T049 Verify all acceptance criteria from the spec are met
- [x] T050 Confirm website builds successfully with both language versions
- [x] T051 Check for console errors or warnings related to i18n functionality
- [x] T052 Verify performance remains optimal with both language versions

## Phase 9: Polish & Cross-Cutting Concerns

### Objective
Address any remaining issues and ensure complete compliance with constitutional requirements.

- [x] T053 Implement handling for untranslated content when switching languages
- [x] T054 Add fallback mechanism for missing Urdu translations
- [x] T055 Ensure all translations maintain formal, technical, and educational quality in Urdu
- [x] T056 Prevent hallucinated or inaccurate translations in chatbot responses
- [x] T057 Test edge case: user navigates to non-existent language URL
- [x] T058 Test edge case: language setting conflicts with URL routing
- [x] T059 Verify English remains source of truth with Urdu derived from English
- [x] T060 Ensure no auto-translation or runtime translation occurs
- [x] T061 Optimize build performance with i18n implementation
- [x] T062 Verify SEO impact of URL routing and language switching
- [x] T063 Update documentation to reflect i18n implementation
- [x] T064 Create runbook for managing Urdu translations

## Parallel Execution Examples

- Tasks T031-T034 can be executed in parallel with different team members handling different documentation modules
- Tasks T037-T040 can be executed in parallel with UI and navigation elements handled separately
- Tasks T024-T027 can be executed in parallel with frontend and backend work happening simultaneously