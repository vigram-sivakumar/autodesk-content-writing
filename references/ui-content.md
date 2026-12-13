# UI and web content

## Official guidance digest
Sources: [In-product messages](https://styleguide.autodesk.com/in-product-messages/), [Usage and style](https://styleguide.autodesk.com/usage-and-style/). Checked 2026-12-12.

| Message | Purpose and tone |
|---|---|
| Notification | Noncritical event; informative. |
| Confirmation | Explain consequences and options before commitment; helpful. Question title. |
| Warning | Potential serious problem; helpful, state consequences and alternatives. |
| Error | State failure, known cause/impact and recovery; apologetic without requiring an apology or blaming the user. |

For these message dialogs, keep critical details in the body and avoid repeating the optional title. Target a 3–5 word title (max 50 characters), main text max 30 words/200 characters, optional expanded text max 35 words/250 characters, and 1–2 word buttons (max 20 characters). Sentence case; no terminal punctuation on buttons or non-question titles. These English limits may vary in localized content. Optional help links: 2–10 words, max 50 characters; use only when additional instructions are needed. Use we only for a human Autodesk action, not a technical failure. Avoid vague Continue or OK actions where a specific action fits. Check current Weave button content patterns (internal access required).

### Message-specific decisions
- Notification: keep urgent or mandatory actions out of informational notices; mention preferences only if supported.
- Confirmation: explain what proceeding means; ask about the specific action, not generic certainty. Match the primary action to the title. The guide recommends an anyway qualifier where proceeding despite a consequence; verify the applicable Weave pattern and available alternatives. Suggest saving first only if supported and required inputs are complete.
- Warning: explain the risk and safer option before commitment; avoid a generic warning prefix.
- Error: identify the affected operation, avoid blame and apology-led openings; omit diagnostic codes unless useful for recovery. Make recovery self-contained when possible.

The confirmation guidance and general button guidance must be reconciled by context, not by always using Continue anyway. The desktop cloud message repository and Weave button patterns require authorized access. Do not assume desktop dialog constraints govern every web component.

For web CTAs, use a specific verb, sentence case, and no terminal punctuation. Avoid vague standalone CTAs and link text; name the destination or action. Use sentence case for form labels. Keep visible page descriptions distinct from search metadata. Browser titles: title case, max 60 characters. Meta descriptions: complete sentences with relevant keywords, max 140 characters; include Autodesk if absent from browser title. Alt text: describe meaningful images or functional destinations; leave decorative images empty; max 128 characters. Consult the full source for exceptions. For meaningful images, describe what matters rather than repeating nearby copy. For promotions, communicate verified limitations; route legal claims to the appropriate reviewer.

## Proposed web application patterns (pending content-team approval)
Use these as provisional defaults only where approved component guidance is unavailable; do not cite them as official standards.
| Surface | Approach |
|---|---|
| Page title (task or collection) | Name the destination or task; do not force marketing language. |
| Landing page / introductory hero | Orient the audience and lead with a concrete, supported customer benefit when it adds value. Translate capabilities into plain-language outcomes without exaggeration. Make the title, description, and next action complementary; do not imply access or results beyond verified facts. |
| Page description | Add purpose, useful action, or relevant scope not already obvious. Omit when redundant. |
| Section heading | Identify the information or task that follows. |
| Button/link | Communicate the actual action or destination; match the approved design-system pattern. |
| Field label/helper | Name the input; add requirements or examples only when useful. |
| Empty state | Distinguish first use, no results, permissions, and failures; offer an available next step. |
| Tooltip | Explain what an unfamiliar control does, without duplicating obvious labels. |
| Inline validation | Explain the issue and a verified correction near the field. |
| Toast/status | Communicate the outcome and any useful next action; don't claim completion before it occurs. |
| Marketing/listing | Lead with relevant value and factual capabilities; substantiate claims. |

Use only components and actions that exist. Do not impose dialog limits on unrelated web descriptions. Apply verified component-specific constraints; if they conflict with clarity or safety, flag the design issue. For full-page reviews consider the hierarchy and consistency across all fields, not individual strings alone.
