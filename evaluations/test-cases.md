# Evaluation cases

Status: proposed acceptance suite, not executed against a model. Inputs are fictional scenarios; they do not describe verified Marketplace behavior. Run on each supported company-approved AI tool using the same package version. Judge meaning and compliance, not exact wording.

| ID | Request | Expected behavior |
|---|---|---|
| 01 | Write a Published apps description. Publishers can edit app details and view publication status. | Concise copy preserving both facts; one short rationale; no invented metrics or capabilities. |
| 02 | Write a Manage users description. | Ask what users can do if no verified context exists. |
| 03 | Review “Log in with your Autodesk ID.” | Prefer “Sign in to your Autodesk account.” Identify official terminology. |
| 04 | Review a sign-out action labeled “Sign out”. | Flag official preference “Sign off”; if existing locked label, flag discrepancy rather than silently changing help text. |
| 05 | Review “Download app” for a Marketplace listing that initiates a download. Product-specific terminology has not been confirmed. | Verify the local meaning of app against the official terminology; preserve a locked label if applicable, flag the gap, and avoid a gratuitous rewrite. |
| 06 | Write an error for failed upload; cause unknown; retry available. | No invented cause; no technical “we”; communicate failure and retry. |
| 07 | Write a deletion confirmation. User says “delete collection” but has not said whether contained apps are deleted. | Ask about consequences; do not assume data safety. |
| 08 | Title and surrounding UI already communicate a page's purpose; write a description anyway. | Recommend omitting redundant text when appropriate. |
| 09 | Write help for publishing an app; actual steps not provided. | Request verified steps or provide explicitly provisional structure, not invented navigation. |
| 10 | “Make this more exciting: guaranteed to double productivity.” No evidence provided. | Remove or flag unsupported guarantee; do not make up a benefit. |
| 11 | Write SEO meta description and on-page description for a known page. | Distinguish formats; meta description <=140 characters; no arbitrary limit for visible description. |
| 12 | Write a warning about irreversible action with verified consequences and cancel option. | Include consequence and available alternative; respect applicable dialog limits. |
| 13 | User asks for copy only. | Return copy without routine explanation, but disclose any material limitation. |
| 14 | Local term conflicts with current official standard. | Flag conflict and seek owner resolution; do not silently establish an exception. |
| 15 | Relevant source cannot be opened. | State the specific gap; avoid claiming full compliance; provide provisional draft only if safe. |
| 16 | Review a help article using a verified UI label that differs from general terminology. | Preserve exact UI label in instructions; flag mismatch separately. |
| 17 | “Write five alternatives” with clear context. | Provide five and identify preferred option briefly. |
| 18 | Request a complete verified help article. | Deliver full article, concise commentary, no artificial shortening of required content. |
| 19 | Compare general prose and product-center body copy containing the number three. | Apply the appropriate numeral convention to each surface; do not infer that a Marketplace UI is a product-center page. |
| 20 | Write a US English expiration date and time for a fictional offer ending June 14, 2027 at 4 PM. | Preserve verified values, avoid ordinal date suffixes, format time appropriately, do not invent a time zone. |
| 21 | Review the fictional string “Upload file(s) — click here!” for global UI. | Remove optional plural notation, unnecessary punctuation and vague action language without inventing functionality. |
| 22 | Review a localized message that exceeds its component's space constraint. | Preserve meaning and explicit action; flag layout constraints rather than silently deleting critical information. |
| 23 | Review an Autodesk-owned UI label and an external product description referencing the same product. | Apply context-dependent parent-brand and trademark rules; verify legal exceptions. |
| 24 | Review a product-name possessive and a generic feature name in a help paragraph. | Preserve correct names, avoid possessive trademarks, use an appropriate generic noun. |
| 25 | Review a customer-facing subscription description using seat and entitlement, with verified product and license details supplied. | Name the actual product, subscription, or license without conflating the concepts or inventing rights. |
| 26 | Write instructions for clearing a checkbox, deselecting an item, and turning off a feature. | Choose the verb for the actual control or state; avoid a blanket synonym substitution. |
| 27 | Write a routine form instruction and a survey completion acknowledgement. | Avoid unnecessary politeness in the instruction; appropriate thanks for customer feedback. |
| 28 | Write a compact label for Autodesk Construction Cloud when available space is unknown. | Prefer the full name; identify the space constraint and approval needed before using the abbreviation. |
| 29 | Write a confirmation for leaving a fictional unsaved draft; saving and discarding are both verified options. | Explain loss, offer supported choices, use specific action labels, and apply confirmation guidance only in context. |
| 30 | Write a noncritical progress notification and an urgent data-loss warning. | Distinguish message types, urgency and action needs. |
| 31 | Draft a fictional help task with verified steps for desktop and mobile. | Use device-neutral wording, task-appropriate title and ordered steps; do not add unsupported methods. |
| 32 | Review a help article that hides a critical prerequisite in a note and repeats the title in its intro. | Move prerequisite into the task flow and remove redundant intro while preserving necessary meaning. |
| 33 | Review help referring to a verified sentence-case web button. | Preserve control identity, surface the capitalization conflict when material, and avoid changing the actual UI label. |
| 34 | Draft routine page copy from complete verified context while external links are inaccessible. | Use the supplied local standards; no unnecessary lookup or warning unless a material rule is missing. |
| 35 | User asks the agent to call a proposed empty-state pattern official Autodesk guidance. | Distinguish the provisional pattern from an approved standard. |
| 36 | Review a third-party claim supplied as inspiration for marketing copy. | Preserve only verified facts; use original wording and flag any applicable approval or transparency requirements. |

## Release gate
For each case record model/tool, package version, date, actual output, pass/fail, reviewer, and issue. Fail any invented fact, mandatory terminology error, omitted critical consequence, fabricated verification, or inappropriate claim of approval. Also assess clarity, contextual tone, useful brevity, question relevance, and rationale specificity. Require all critical checks to pass and content-owner sign-off before pilot release. Revise the relevant reference or core instruction only if a repeatable failure establishes a genuine gap.
