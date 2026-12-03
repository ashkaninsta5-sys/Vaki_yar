# Vakeel-Yar Architecture

## 1. Scope
Vakeel-Yar is a Persian-first legal education and research application for Iranian law. The architecture prioritizes source provenance, legal-text integrity, version history, privacy, and explainable search results.

## 2. Logical components

### Client application
- Persian (fa-IR) interface with RTL as the default direction.
- Search, document catalogue, article reader, amendment timeline, related authorities, and saved research.
- Clearly separates primary-source text from summaries and AI-generated explanations.
- Contains no privileged service credentials.

### Application/API layer
- Authenticates users and enforces authorization for every private resource.
- Provides catalogue, search, document, article, citation, note, and administration endpoints.
- Validates input and applies rate limits to expensive operations.
- Logs security-relevant events without unnecessarily recording sensitive research content.

### Legal-content ingestion
- Imports documents only from identified sources.
- Stores source URL, issuing authority, dates, retrieval timestamp, document checksum, and verification status.
- Parses documents into chapters, sections, articles, and notes while retaining the source artifact.
- Sends uncertain parsing results to human review instead of silently publishing them.

### Data layer
Core entities: legal_documents; document_versions; legal_articles; amendments; legal_sources; judicial_decisions; citations; research_notes; folders; ingestion_jobs; review_events.

- Legal documents store title, type, authority, approval/publication/effective dates, status, jurisdiction, and canonical source.
- Document versions store immutable source snapshots, checksum, retrieval date, and verification metadata.
- Articles store document version, article number, original text, normalized search text, and ordering.
- Amendments link affected provisions to amending instruments and before/after references.
- Sources record publisher, URL, source class, reliability, and verification notes.
- Decisions record court/authority, public case identifier when available, date, subject, text, and source.
- Citations provide typed links among provisions, amendments, regulations, decisions, and documents.
- Notes and folders are user-owned private research material with strict ownership checks.

Use relational constraints and indexes for stable identifiers, document versions, article lookup, and full-text search. Keep original source text immutable.

## 3. Search and retrieval
- Support exact article-number lookup and full-text Persian search.
- Normalize Arabic/Persian character variants and whitespace in a separate search field; never modify preserved source text.
- Return snippets with document title, article number, version/status, and source provenance.
- Rank exact legal references above broad semantic matches.
- If semantic retrieval is added, show the underlying passages and citations.

## 4. AI-assisted explanation
- AI may summarize, explain, compare versions, and suggest related provisions.
- AI must operate on retrieved, versioned source passages rather than unsupported recollection.
- Every factual legal proposition should be traceable to a source passage.
- Distinguish verbatim quotation, editorial explanation, and model-generated analysis.
- If sources are missing or contradictory, say so and request verification.

## 5. Security and privacy
- Private notes and folders are private by default.
- Enforce row-level or equivalent server-side authorization for all user-owned records.
- Keep secrets in server-side environment variables or a managed secret store.
- Do not place personal case evidence or confidential client documents in public repositories.
- Minimize logs and define retention for user content.
- Apply secure upload validation, file-size limits, malware scanning where available, and access-controlled downloads.

## 6. Reliability and quality
- Unit-test Persian text normalization, article parsing, citation linking, and version comparisons.
- Integration-test authentication, authorization, search, and ingestion failure paths.
- Track ingestion failures and human-review status.
- Provide clear empty, loading, stale-source, and error states.
- Back up the database and document restoration procedures before production launch.

## 7. Deployment
The exact framework, hosting provider, database, and authentication provider are intentionally not prescribed until the repository implementation and deployment constraints are inspected. Keep configuration environment-driven and document each selected service before production use.
