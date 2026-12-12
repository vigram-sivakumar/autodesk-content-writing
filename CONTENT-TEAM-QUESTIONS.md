# Content team questions

Purpose: resolve gaps that cannot be answered reliably from the public [Brand Hub](https://brand.autodesk.com/) and [Editorial Style Guide](https://styleguide.autodesk.com/), or that require decisions about the AI writing workflow. Do not ask the team to restate documented public standards. All questions are open until answered.

## Questions

| ID | Question for the content team | Update after confirmation |
|---|---|---|
| Q01 | Are there current internal content standards, exceptions, or recent updates beyond the public guides? Which source takes precedence when guidance differs? | RULES.md (authority); relevant reference |
| Q02 | Where can we find the current Weave content guidelines and approved desktop cloud message examples? Which patterns and limits apply to Marketplace components, including confirmation actions? | references/ui-content.md |
| Q03 | Is there an approved Marketplace terminology list? What is the official product name and capitalization? When should we use app, application, add-on, extension, or software? The public word-list summary flags a possible difference for Marketplace use; confirm against the authoritative entry. | references/product-context.md (local); references/terminology.md (company-wide only) |
| Q04 | Are there preferred terms and definitions for customers, publishers, administrators, listings, submission, publication, approval, subscriptions, entitlements, and installation? Which concepts must remain distinct? | references/product-context.md |
| Q05 | Where can we find verified Marketplace user journeys, capabilities, state definitions, and actual UI labels? Who owns changes to those facts? | references/product-context.md |
| Q06 | Are there Marketplace-specific voice or tone requirements for transactional UI, marketing/listings, and help beyond the public brand voice? | references/brand-voice.md (general); references/product-context.md (local) |
| Q07 | Are there additional accessibility, inclusive-language, localization, or regional writing requirements for our surfaces beyond the public guidance? | references/editorial-style.md; references/ui-content.md for component-specific requirements |
| Q08 | Are there approved internal help, troubleshooting and release-note templates, and access to the Acrolinx Term Browser? Should exact sentence-case web labels retain their displayed capitalization in help where legacy help guidance prescribes title case? | references/help-content.md |
| Q09 | Can you identify a small representative set of approved examples for page descriptions, navigation, UI messages, and help, including why the copy was chosen and which variants are unacceptable? | relevant surface reference; evaluations/test-cases.md if a reusable test is warranted |
| Q10 | Which AI tools and input types are permitted? What rules apply to confidential context, source retrieval, AI disclosure, originality, and human review? | RULES.md |
| Q11 | Which content can employees draft or review themselves, and which needs content, legal, accessibility, security, or other specialist approval before publication? Who approves exceptions? | RULES.md |
| Q12 | For AI interactions, is one recommended copy plus a brief specific rationale appropriate? When should it ask questions, offer alternatives, cite a rule, or escalate rather than draft? | RESPONSE.md (format); SKILL.md (judgment only) |
| Q13 | What failures would make AI output unacceptable? Can content designers supply representative evaluation cases and agree on acceptance criteria and sign-off? | evaluations/test-cases.md |
| Q14 | Who owns each reference, who approves changes, and how should updates to official standards reach employees using the skill? | README.md; COVERAGE.md (source status only) |

## Record answers

Use the question ID, answer or decision, scope (company-wide or product-specific), authoritative source or approved decision link, owner, date, and status (proposed / approved / unresolved). Partial answers are welcome. Do not put confidential answers or internal links in a public repository; store them only in an authorized environment.

## Agent instructions for applying answers

1. Read README.md, RULES.md, COVERAGE.md, and the current target references before editing. Identify the question ID and whether the answer is a verified fact, approved standard, proposed preference, example, or unresolved issue.
2. Check the source, authority, scope, and approval status; ask for missing details only if material. Do not treat informal feedback as company policy or silently resolve conflicts with official standards.
3. Use the mapping above as a starting point, not a mandate to edit every listed file. Update the single canonical owner of each decision. Cross-reference rather than duplicate. Keep product-specific facts out of general standards; use examples as evidence, not rules.
4. Keep core instructions concise. Change SKILL.md, RULES.md, or RESPONSE.md only when the answer changes their actual responsibility. Add a test only for a meaningful behavioral requirement or regression risk.
5. Preserve rationale, source, scope, approval and date. Update COVERAGE.md only for confirmed changes in coverage; leave unanswered questions open. In an authorized environment, record decisions with their IDs and mark the corresponding questions resolved. Do not fabricate approval.
6. Regenerate with `python3 scripts/build_portable.py` whenever runtime guidance changes; run the same command with `--check`, verify links, and evaluate affected cases. Report changes, unresolved conflicts, and checks actually performed in a short summary. Do not merge or release without owner approval.

The remaining public-source audit is independent work; consult COVERAGE.md rather than asking the content team to reproduce the public guides.
