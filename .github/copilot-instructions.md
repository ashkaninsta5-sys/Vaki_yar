# Vakeel-Yar (وکیل‌یار) — Copilot Instructions

## Product purpose
Build Vakeel-Yar as a Persian-first legal education and research platform focused on Iranian law. Help users locate authoritative legal texts, understand provisions, compare amendments, and trace related regulations and judicial decisions. This is an information and research aid, not a substitute for a licensed lawyer or an official legal source.

## Legal-content rules
- Prefer primary, official sources: Official Gazette, Parliament, Judiciary, Administrative Justice Court, and other competent public authorities.
- Never fabricate a statute, article number, amendment, repeal status, precedent, citation, effective date, or source URL.
- Keep original Persian legal text separate from editorial explanation, summaries, and AI-generated analysis.
- Record official title, issuing authority, approval/publication dates when verified, effective date when verified, source URL, retrieval date, and version/status.
- Mark uncertain information explicitly. Do not silently resolve conflicting versions.
- Preserve historical versions and amendment history; never overwrite source text without versioning.
- Identify sources and distinguish quoted law from interpretation in every generated legal answer.
- Do not present AI output as binding legal advice or guarantee a court outcome.

## Language and UX
- Default language is Persian (fa-IR), with correct RTL layout and Persian typography.
- Preserve source text exactly. Use plain, precise legal Persian in explanations.
- Ensure accessible contrast, keyboard navigation, responsive layouts, and clear loading/error states.

## Engineering
- Inspect the existing project structure before broad changes.
- Keep components small, typed, and reusable. Validate external and user-supplied data.
- Never commit secrets, API keys, credentials, private case material, or personal data.
- Keep privileged keys server-side and enforce authorization on the server.
- Add tests for parsing, search, versioning, citations, and access control.
- Document migrations and breaking changes. Prefer small, reviewable commits.
- Do not claim a feature is complete unless implemented and tested.

## Initial product areas
1. Legal library and document metadata.
2. Full-text search with filters for law, regulation, article, date, authority, and status.
3. Article view with original text, amendments, explanations, and linked authorities.
4. Judicial decisions and precedents with source traceability.
5. Saved research notes and private-by-default case folders.
6. Admin workflows for source verification, ingestion, and version review.

## Definition of done
A change is complete only when implemented, relevant tests pass, legal-source provenance is preserved, RTL behavior is checked, and documentation is updated.
