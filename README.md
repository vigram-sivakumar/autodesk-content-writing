# Autodesk content writer

Version: 0.1.1-draft.7 · Status: evaluation draft (not released) · Public sources checked: 2026-12-12

An AI content design skill for Autodesk customer-facing web experiences, Marketplace UI and help content. This is a proposed working package, not an Autodesk-approved standard. Human approval remains required.

## Use
- In an Autodesk-approved tool that supports Agent Skills, install the runtime skill directory using the tool's instructions; its folder must be named `autodesk-content-writing` to match SKILL.md. Include SKILL.md, RULES.md, RESPONSE.md and references/; the research and evaluation files are for maintainers.
- In an approved chat tool without skill support, attach the generated [autodesk-content-writer-portable.md](autodesk-content-writer-portable.md). Alternatively attach all three core files and relevant references. Say: “Use the attached content-writing skill for this conversation.”
- Then describe the task naturally. A title, user goal, available actions and constraints are usually enough. For a review, include the existing copy and surrounding context if available.
- Example: “Write a description for Published apps. Publishers can edit app details and see publication status.”
- Use company-approved tools and data handling practices. Review and validate drafts before publication. External research is restricted to registered references and explicitly authorized task sources; maintain the product-source allowlist in `references/product-context.md`.

## Maintain
| File | Owns | Suggested owner |
|---|---|---|
| SKILL.md | Workflow and judgment | Skill maintainer + content design |
| RULES.md | Authority and mandatory safeguards | Content design + policy owners |
| RESPONSE.md | Interaction and output | Content design |
| references/brand-voice.md | Brand voice and principles | Brand/content design |
| references/editorial-style.md | Editorial and global writing | Content design |
| references/terminology.md | Word usage and naming | Content design |
| references/ui-content.md | UI and web patterns | UX content design |
| references/help-content.md | Documentation patterns | Learning/support content |
| references/product-context.md | Product facts and local language | Product owner + content design |
| evaluations/test-cases.md | Behavioral checks and examples | Content design + QA |

Maintain one canonical directory. Edit only the file that owns the decision; keep source links next to guidance. Do not manually edit the portable export. Rebuild it with `python3 scripts/build_portable.py`; verify with `python3 scripts/build_portable.py --check`. Python 3 is only needed by maintainers. The export includes the three core files and six references, not research or tests.

For each update: identify the actual failure or source change, confirm authority, make the smallest change, test affected cases, obtain owner approval, then increment the version and distribute the updated files. Record owner, date, change and source in version control. Prefer concise tables and bullets; split a reference only when it has a distinct subject. Avoid repeating official guidance in multiple files.

## Research status
See [COVERAGE.md](COVERAGE.md) for the source audit, pending topics, and internal dependencies, and [CONTENT-TEAM-QUESTIONS.md](CONTENT-TEAM-QUESTIONS.md) for decisions requiring content-team input. Research drafts remain separate from the approved baseline until reviewed.

## Before rollout
Confirm internal Weave content patterns, Marketplace terms and product facts, internal AI/data policies, and content approval routes. Assign owners and test across the actual approved tools. The guidance is selectively summarized, not a full offline mirror; specialist cases require the original source through authorized access. Do not represent this pilot as official Autodesk policy.

## Repository scope
This public repository contains short original summaries and proposed guidance, not a redistribution of the detailed guides. Autodesk identifies the detailed Editorial Style Guide as restricted to employees and vendors. See its [trademark guidance](https://www.autodesk.com/company/legal-notices-trademarks/trademarks/guidelines-for-use). Move fuller source-derived reference material to an authorized environment before expanding it. Keep internal Autodesk information, customer data, proprietary examples, and unpublished product knowledge in authorized company systems.
