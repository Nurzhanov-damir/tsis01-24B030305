# Design

## Sitemap and wireframes
diagrams/sitemap.mmd, diagrams/wireframe_desktop.mmd, diagrams/wireframe_mobile.mmd

## UML diagrams
Sequence: diagrams/sequence_language.mmd. Component: diagrams/component.mmd.

## Architecture and page structure
Static site without a build step: index.html (structure), css/style.css (presentation), js/i18n.js (content), js/main.js (behaviour). Each content block is a section with a data-section attribute.

## Navigation
Anchor links to sections. Below 600 px the links are behind a Menu button.

## Language switching
Each translatable element has data-i18n="key". main.js replaces its text from I18N[lang] and updates html lang, the title and the meta description.

## Storage
Only the selected language, in localStorage. If storage is blocked the site still works.

## Design decisions and trade-offs
1. One page instead of several. Gain: language and navigation stay consistent, nothing is duplicated. Cost: one long page and one shared title.
2. JavaScript dictionary instead of separate pages per language. Gain: one HTML file, content separate from structure. Cost: without JavaScript only English is shown, and search engines see mainly English.
3. No CSS framework. Gain: small, no third-party licenses, every rule can be explained. Cost: styles are written by hand.

4. Content-Security-Policy limited to own files. Gain: injected external code is blocked. Cost: any future external resource must be added to the policy.

## Reused components
None.
