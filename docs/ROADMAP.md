# Vakeel-Yar Roadmap

This is an initial delivery plan. Items are not complete until implemented, tested, and verified against authoritative sources.

## Phase 0 — Repository foundation
- [ ] Establish application framework and folder structure.
- [x] Add project-wide engineering and legal-content instructions.
- [x] Document the initial architecture and roadmap.
- [ ] Add environment-variable example with placeholders only.
- [ ] Add linting, formatting, type-checking, and test commands.
- [ ] Add CI checks for pull requests.

## Phase 1 — Legal library MVP
- [ ] Implement Persian RTL application shell and navigation.
- [ ] Define schema for documents, versions, articles, sources, and amendments.
- [x] Build initial legal-document catalogue with status filter (local MVP; authority/date filters pending).
- [ ] Build document and article reader pages.\n- [x] Add a standalone Civil Code research workspace with article-level records, legal-status labels, source URLs, search, and JSON backup/restore (local browser storage; source verification and bulk official-text ingestion pending).
- [x] Add optional official number, adoption date, and effective date fields to the local MVP; preserve source text and display entered provenance metadata (formal source verification pending).
- [x] Add initial article-number and full-text search across locally stored documents.
- [ ] Add source verification status and stale-source warnings.

## Phase 2 — Research and cross-references
- [ ] Add amendment timelines and version comparison.
- [ ] Link related statutes, regulations, and judicial decisions.
- [ ] Add saved notes and private research folders.
- [ ] Add exportable research reports with citations.
- [ ] Add audit trail for content changes and editorial review.

## Phase 3 — AI-assisted legal research
- [ ] Implement retrieval grounded in verified legal passages.
- [ ] Generate explanations that cite exact documents and articles.
- [ ] Clearly label quotations, summaries, and AI analysis.
- [ ] Add uncertainty handling for conflicting or incomplete sources.
- [ ] Evaluate answers against a curated legal test set before release.

## Phase 4 — Administration and production readiness
- [ ] Build ingestion and human-review dashboard.
- [ ] Add role-based access control and security review.
- [ ] Add backups, monitoring, rate limits, and retention controls.
- [ ] Complete accessibility, responsive, and RTL testing.
- [ ] Publish deployment and recovery runbooks.

## Initial legal-content priorities
1. Constitution of the Islamic Republic of Iran.
2. Civil Code of Iran (قانون مدنی): dedicated workspace and source manifest started; article-by-article ingestion, reconciliation of numbering, amendments, and official verification remain pending.
3. Civil Procedure Code (۱۳۷۹), with article-level text and amendment status.
4. Criminal Procedure Code (۱۳۹۲), with article-level text and amendment status.
5. Administrative Justice Court legislation and amendments.
6. Islamic Penal Code and related human-rights/cybercrime provisions.
7. UN Charter and other relevant international instruments.
8. Labour law (قانون کار ۱۳۶۹): پرونده پژوهشی مستقل و دامنه ملحقات ایجاد شد؛ ورود متن کامل ۲۰۳ ماده و ۱۲۱ تبصره، تطبیق اصلاحات، گردآوری آیین‌نامه‌ها و آرای مرتبط همچنان در انتظار انجام و راستی‌آزمایی است. See [Labour Law research dossier](legal-content/labor-law-research-fa.md).
9. Arbitration laws and selected binding judicial precedents.

## Release gates
- No legal text is published without source metadata and a verification state.
- No AI answer is presented as authoritative law without traceable citations.
- No private user research or confidential case evidence is exposed publicly.
- All critical authorization and source-integrity tests pass.


## Civil Code import and verification status (2026-12-04)
- [x] Import 1,339 article records into the dedicated Civil Code dataset.
- [x] Connect the dedicated Civil Code reader to the imported dataset.
- [x] Run a structural quality check: 1,339 records, no empty text fields, no duplicate article numbers.
- [x] Remove one non-statutory promotional footer appended to the end of Article 1335; preserve the statutory wording.
- [ ] Verify every article and amendment against the Official Gazette / authoritative national legal database.
- [ ] Determine current, amended, historical, or repealed status per provision only after primary-source review.
- [ ] Confirm GitHub Pages deployment and perform a real browser test.


## Family Protection Law and divorce rights
- [x] Create dedicated research dossier for the Family Protection Law (1391) and 58-article structure.
- [x] Create a dedicated divorce and financial rights research file covering mahr, maintenance, ajrat al-mithl, nahleh, asset-sharing clauses, dowry trousseau, child support and enforcement.
- [x] Add source and amendment audit, including the current legislative status of the proposed 14-coin amendment (not treated as enacted law unless official enactment is verified).
- [ ] Ingest and verify the full official text of all 58 articles and amendments against the Official Gazette.
- [ ] Ingest the Family Protection Law executive regulation, Financial Judgments Enforcement Act 1394 and executive regulation, and divorce/consultation/arbitration rules.
- [ ] Build article-by-article analysis and case-law index for divorce and financial rights.


## Family Protection Law article-level progress (2026-12-04)
- [x] Add article-by-article analysis for Family Protection Law Articles 1–23: [family-law-articles-001-023-fa.md](legal-content/family-law-articles-001-023-fa.md).
- [ ] Verify the exact text and amendment history of Articles 1–23 against official Gazette images and Qavanin.
- [ ] Add article-by-article analysis for Articles 24–39, especially divorce pathways, arbitration, Article 29 financial rights, and Articles 32–36 deadlines.
- [ ] Add the executive regulation and linked procedural rules as separate versioned sources.


## Family Protection Law divorce chapter progress (2026-12-04)
- [x] Add article-by-article analysis for Articles 24–39: [family-law-articles-024-039-divorce-fa.md](legal-content/family-law-articles-024-039-divorce-fa.md).
- [x] Document the distinction between the six-month validity of a divorce judgment (Article 33) and the three-month validity of a no-reconciliation certificate (Article 34).
- [x] Map Article 29 financial and child-related determinations and Article 30 reimbursement claims.
- [ ] Add article-by-article analysis for Articles 40–48 (custody, visitation, child support, survivor pension).
- [x] Add article-by-article analysis for Articles 49–56 (criminal provisions): [family-law-articles-049-056-criminal-fa.md](legal-content/family-law-articles-049-056-criminal-fa.md).
- [ ] Verify amendments, executive regulations, and judicial interpretations against official sources.


## Family Protection Law custody and survivor benefits progress (2026-12-04)
- [x] Add article-by-article analysis for Articles 40–48: [family-law-articles-040-048-custody-pension-fa.md](legal-content/family-law-articles-040-048-custody-pension-fa.md).
- [x] Cover custody enforcement, best interests, relocation and travel abroad, post-death custody, child assets, child support enforcement, and survivor benefits.
- [ ] Add article-by-article analysis for Articles 49–56 (criminal provisions).
- [x] Add a dedicated review of Articles 57-58 and the 69-article Family Protection Law executive regulation: [family-law-articles-057-058-and-executive-regulation-fa.md](legal-content/family-law-articles-057-058-and-executive-regulation-fa.md).
- [ ] Verify current pension-fund and Social Security rules against the survivor-benefit provisions in Article 48.


## Family Protection Law criminal chapter progress (2026-12-04)
- [x] Add article-by-article analysis for Articles 49–56: [family-law-articles-049-056-criminal-fa.md](legal-content/family-law-articles-049-056-criminal-fa.md).
- [x] Separate civil/enforcement consequences from criminal offences, especially Articles 40/54 and civil maintenance claims/Article 53.
- [x] Flag grading, monetary fine adjustment, and transitional case-law checks against the current Penal Code.
- [ ] Add and review the executive regulation under Article 57 and the repeal inventory under Article 58.
- [ ] Verify all 58 articles and amendments against Official Gazette images and authoritative current sources.


## Family Protection Law closing provisions and executive regulation (2026-12-04)
- [x] Analyze Articles 57 and 58 and catalogue the repealed enactments and the express saving for بند «ب» تبصره ۶ قانون اصلاح مقررات مربوط به طلاق.
- [x] Catalogue the 69-article, 10-note executive regulation (1393/11/27) and its visible amendments/repeals in the Qavanin print: Articles 10, 32, 33, 34, 36 and 47 amended 1402/07/08; Articles 14 and 15 repealed 1400/06/07; Article 34 note added 1402/07/08.
- [x] Add dedicated research file: [family-law-articles-057-058-and-executive-regulation-fa.md](legal-content/family-law-articles-057-058-and-executive-regulation-fa.md).
- [ ] Ingest all 69 regulation articles and 10 notes into structured, versioned data and verify against official publication images.
- [ ] Reconcile all 58 statute articles, amendments, regulations, and current judicial interpretations against primary sources.


## Structured Family Regulation Dataset
- [x] Create a versioned JSON manifest for all 69 regulation articles: [family-law-executive-regulation-articles.json](legal-content/family-law-executive-regulation-articles.json).
- [x] Correct the regulation note count to 12 based on the consolidated text attributed to Qavanin.
- [ ] Transcribe and verify each article and all 12 notes against the official consolidated source and Official Gazette images; manifest text remains null until verified.
- [ ] Implement an application import/view path for the regulation dataset after schema and validation tests.


## Family Regulation transcription progress
- [x] Transcribe Articles 1-15 into versioned JSON, including notes for Articles 2, 4, 7 and 8.
- [x] Add a separate article-by-article analysis file for Articles 1-15.
- [x] Record Article 10 as amended 1402/07/08.
- [x] Preserve historical text of Articles 14 and 15 with repealed status from 1400/06/07.
- [ ] Continue transcription with Articles 16-29, then 30-46, 47-56 and 57-69.
- [ ] Verify each article against Official Gazette images; current transcription is not yet officially image-verified.


## Family Regulation transcription progress update
- [x] Transcribe Articles 16-31 into the structured JSON.
- [x] Transcribe Articles 35-46 into the structured JSON.
- [ ] Complete full current text of amended Articles 32, 33 and 34 (amendment date label: 1402/07/08); do not infer missing text.
- [x] Add separate dossier for Articles 16-46.
- [ ] Continue with Articles 47-69 after closing the missing 32-34 text, and then perform Official Gazette image verification for all articles.


## Family regulation executive regulation: transcription completed
- [x] Enter amended full text of Articles 32-34 (amendment 1402/07/08).
- [x] Enter Articles 47-69 into structured JSON.
- [x] Add analytical dossier for Articles 47-69.
- [x] Update source audit and article 16-46 dossier.
- [ ] Reconcile Article 29 with the original promulgation / Official Gazette because it is not visible in the current Qavanin printed sequence.
- [ ] Compare all 69 articles against Official Gazette page images and verify notes/amendments.


## Official-source audit progress
- [x] Retrieve the original Official Gazette reproduction and visually confirm the date 1393/11/27 from page 1 image.
- [x] Cross-check the 1402/07/08 amendment against the consolidated print for Articles 10, 32, 33, 34, 36 and 47.
- [x] Supplement Article 21 with the storage-cost sentence, Article 27 with recovery of undue duplicate pension and its disability note, and Article 29 with its explanatory paragraph.
- [ ] Resolve Article 25's conflicting reference date for the Civil Service Employment Act against the original act itself.
- [ ] Inspect the original Gazette image at high resolution to conclusively verify the number range in Article 29 (the consolidated text and independent sources read 49-56).
- [ ] Complete article-by-article image verification for all 69 provisions and set verifiedAgainstOfficialGazette=true only where image comparison is actually complete.


## Resolved cross-reference
- [x] Resolve Article 25's Civil Service Employment Act date: 1345/03/31, corroborated by the Act text and Official Gazette issue metadata (No. 6226, 1345/04/18).
- [x] Add an explanatory cross-reference to Civil Service Employment Act Articles 86 and 87 in the Articles 16-46 dossier.


## Official Gazette image verification checkpoint
- [x] Visually compare Articles 21, 25, 27 and 29 (including Article 29 note) with Official Gazette Special Issue 755 dated 1393/11/30, pages 2-3.
- [x] Confirm Article 25's Civil Service Employment Act date as 1345/03/31.
- [ ] Continue page-image comparison for remaining articles; do not mark any other article verified until its actual Gazette image has been checked.


## Official Gazette image verification checkpoint 2
- [x] Visually compare Articles 1-9 and 11-24 with pages 1-3 of Official Gazette Special Issue 755 dated 1393/11/30.
- [ ] Verify Article 10's consolidated wording against the 1402/07/08 amendment instrument; original 1393 Gazette image is not sufficient for the amended text.
- [ ] Continue image comparison for Articles 30-69.


## Official Gazette / consolidated-print verification checkpoint 3
- [x] Compare Articles 30-46 with page images 3-5 of the seven-page consolidated Qavanin print.
- [x] Correct Article 31 singular verb: «معلق خواهد ماند».
- [x] Textually cross-check Article 10 against amendment no. 9000/42125/100 dated 1402/07/08.
- [ ] Obtain and compare the original Official Gazette image of the 1402/07/08 amendment before marking Article 10 as Official-Gazette verified.
- [ ] Continue image verification for Articles 47-69 against the applicable consolidated text and amendment instruments.


## Verification methodology correction and final articles checkpoint
- [x] Compare Articles 48-69 with pages 6-7 of the official consolidated Qavanin print.
- [x] Compare amended Article 47 with the 1402/07/08 amendment instrument and consolidated print.
- [x] Correct verification semantics: consolidated-print comparison is tracked separately from original Official Gazette image verification. Articles 30-46 are no longer counted as original Gazette-verified.
- [ ] Compare Articles 30-69 against original Official Gazette publication images and any later amendment publications before marking them Official-Gazette verified.
- [ ] Locate original Official Gazette publication image of the 1402/07/08 amendment for Articles 10, 32, 33, 34, 36 and 47.


## Family counseling centers directive (2026-12-04)
- [x] Add a dedicated research dossier for the 43-article Directive on Formation and Operation of Family Counseling Centers, approved 1403/12/15; record its replacement of the 1396/12/21 directive.
- [x] Analyze referral, consensual divorce, arbitration, child best interests, online counseling, confidentiality, disciplinary offences, procedure, and annual tariff mechanism.
- [x] Flag that the 1403/02/29 tariff amendment belonged to the superseded 1396 directive and must not be treated as current without a later approval under Article 41 of the 1403 directive.
- [x] Distinguish judiciary family counseling centers from marriage/family counseling centers under Article 80(a) of the Seventh Development Plan.
- [ ] Verify the 1403/12/15 directive against an official signed/publication copy.
- [ ] Locate the latest annual tariff approved under Article 41 and the current executive guide / internship bylaw.
- [ ] Review related Administrative Justice Court rulings and any post-1403/12/15 amendments.


## Financial Judgments Enforcement Law and regulation (2026-12-04)
- [x] Create a dedicated research dossier for the 29-article Financial Judgments Enforcement Law (approved 1393/07/15; Expediency Council approval 1394/02/23; Official Gazette publication 1394/04/21).
- [x] Map all 29 statutory articles and the 28-article, 6-note executive regulation approved 1399/06/18.
- [x] Analyze insolvency, burden of proof, 30-day period, installment plans and adjustment, asset discovery, exemptions, transfers to evade debt, exit ban, and the relation to Family Protection Law Article 22.
- [x] Record the need to distinguish the text of Article 22 of the Financial Judgments Enforcement Law from Article 22 of the Family Protection Law.
- [ ] Import the complete statute and all 13 notes into structured JSON and validate article/note counts.
- [x] Import the complete executive regulation (28 articles, 6 notes) into structured JSON; all 28 articles and six notes have been transcribed.\n- [x] Transcribe Articles 1-10 and notes to Articles 4 and 9 into structured JSON; add a Persian article-by-article analysis.\n- [x] Transcribe Articles 11-20 and notes to Articles 12 and 17; add a Persian article-by-article analysis.\n- [x] Transcribe Articles 21-28 and notes to Articles 25 and 26; add a Persian article-by-article analysis.\n- [ ] Resolve the «حبس/جلب» wording discrepancy visible between the consolidated transcription and the reproduced submission PDF by checking the final Official Gazette image.
- [ ] Compare all statutory and regulatory text against Official Gazette images and the current Qavanin consolidation; resolve OCR defects in the Gazette PDF.
- [ ] Review current binding precedent and official interpretive opinions on insolvency, Article 21, Article 24 exemptions, installment adjustment, and exit bans.
- [ ] Recheck the legislative status of any proposed amendment to the 110-coin framework against official parliamentary, Guardian Council, Expediency Council, and Official Gazette records.


## Financial Judgments Enforcement Law: articles 1-10 (2026-12-04)
- [x] Transcribe articles 1-10 into structured JSON, with separate records for notes to articles 2, 3, and 6.
- [x] Add an article-by-article Persian analysis and practical insolvency petition checklist for articles 1-10.
- [x] Record transcription basis and distinguish secondary-source transcription from Official Gazette image verification; zero articles are marked image-verified.
- [ ] Continue transcription with articles 11-20 and their notes.
- [ ] Complete articles 21-29 and remaining notes, then validate the statute's 29 articles and 13 notes.
- [ ] Verify all transcribed text against clear official publication images / authoritative consolidated text; the OCR of the available Gazette PDF is materially corrupted in several passages.


## Financial Judgments Enforcement Law: articles 11-20 (2026-12-04)
- [x] Add articles 11-20 to the structured JSON, including notes to articles 11, 15, and 19.
- [x] Add Persian article-by-article analysis covering installment orders, adjustment, jurisdiction, merchants/legal entities, concealment, sanctions, renewed insolvency, and asset inquiries.
- [ ] Continue with articles 21-29 and remaining notes; validate all 29 articles and 13 notes.
- [ ] Verify all transcribed text against clear official publication images / authoritative consolidated text; image verification remains outstanding.


## Financial Judgments Enforcement Law: complete statute (2026-12-04)
- [x] Transcribe all 29 articles into structured JSON.
- [x] Register all 13 notes (tabseras) and validate count against the statute's closing attestation.
- [x] Add Persian article-by-article analysis for articles 21-29, including fraudulent transfers, travel ban, exemptions from enforcement, corporate debtors, and repeal clause.
- [ ] Perform visual collation against clear original Official Gazette pages; current OCR/secondary text is not image-verified.
- [x] Complete the separate 1399 executive regulation (28 articles, 6 notes) in structured JSON and Persian analysis.\n- [x] Transcribe Articles 1-20 and four notes into structured JSON; add separate Persian analyses for Articles 1-10 and 11-20.\n- [x] Transcribe Articles 21-28 and the remaining two notes; validate all 28 articles and 6 notes.\n- [ ] Complete final Official Gazette image collation and resolve secondary-source textual discrepancies.
- [ ] Add relevant Supreme Court unification decisions, advisory opinions, and cross-references after source verification.

## Financial judgments enforcement — judicial precedents and advisory opinions
- [x] Add an initial structured register of directly relevant Supreme Court General Board unity precedents (Nos. 774 and 817), with dates, holdings, legal effects, article links, and source URLs; official-gazette image verification remains pending.
- [x] Add an initial structured selection of 16 advisory opinions related to the 1394 Financial Judgments Enforcement Act, covering Articles 3, 11, 13, 15, 21, 22, 23 and related enforcement issues; the collection is explicitly non-exhaustive and advisory opinions are distinguished from binding unity precedents.
- [x] Add a Persian research dossier explaining holdings, practical implications, hierarchy of authority, and verification cautions.
- [ ] Continue topic-by-topic retrieval for all 28 articles of the 1399 regulation, especially exemptions from execution, security, leave, and seizure issues.
- [ ] Verify each precedent and advisory opinion against the official publication or issuing authority and add official identifiers/URLs; secondary-source transcription is not final verification.


## Family law precedents and advisory opinions — custody and visitation (2026-12-04)
- [x] Add a dedicated Persian dossier and structured JSON register for custody, visitation, interim visitation orders, child's maintenance, and local venue.
- [x] Register advisory opinions 7/1404/464, 7/97/3366, 7/97/1068, 7/1402/435, 7/97/2827, and 7/92/1811 with legal links and practical notes.
- [x] Add Supreme Court General Board Unity Precedent No. 30 dated 1364/10/03 as a historical cross-reference on legal adulthood and custody; exact official text collation remains pending.
- [x] Explicitly distinguish enforcement of custody orders under Article 40 from obstruction of visitation and the separate routes under Articles 41 and 54.
- [ ] Retrieve issuing-authority originals for all advisory opinions and verify number, date, case number, question, and answer.
- [ ] Retrieve and collate the official full text of Unity Precedent No. 30.
- [ ] Review subsequent legislation and later judicial decisions affecting legal adulthood, custody, visitation, and child maintenance.


## Family law financial rights precedents — 2026-12-04
- [x] Add a research dossier for unification opinion 779 on combining the contractual half-assets condition with wife's remuneration/nahleh.
- [x] Add advisory-opinion records 7/93/1140, 7/92/1237, 7/98/1330, and 7/1403/636 with non-binding status and source-verification caveats.
- [x] Add a structured JSON register for family financial-rights precedents.
- [ ] Obtain and compare official full texts for every listed opinion and opinion 779; attach official publication/source metadata.
- [ ] Complete primary-source research on dowry indexation, insolvency/installments, ojrat al-mesl, nahleh, and half-assets clause interpretation.
- [ ] Reassess older opinions and opinions 708/722 against later legislation before marking current.


## Dowry, insolvency, installments and exempt assets — 2026-12-04
- [x] Add a Persian research dossier on Law on Enforcement of Financial Judgments 2015, key articles 2–11, 16, 18 and 24.
- [x] Record advisory opinions 7/1402/554, 7/1401/926, 7/1400/1319, 7/1403/1108, 7/1405/113 and a pending lead 7/1404/532.
- [x] Add a structured JSON register and a case-analysis checklist.
- [ ] Verify all advisory opinions against official full texts and confirm missing exact dates.
- [ ] Verify the current implementing regulation and Civil Code article 1082 indexation regulation against official sources.
- [ ] Add verified unification opinions on insolvency, proof burdens and execution only after confirming their official numbers and texts.


## Divorce financial rights — ojrat al-mesl and nahleh — 2026-12-04
- [x] Add a Persian research dossier on Civil Code art.336 note, Family Protection Act art.29 and the preserved nahleh provision under art.58(8).
- [x] Record unification opinion 779 and advisory opinions 7/92/275, 7/1400/364 and 7/1400/168 with their distinct legal status.
- [x] Add structured JSON records and a practical evidence/review checklist.
- [ ] Attach official gazette/statutory copies and official advisory-opinion records; verify the exact preserved wording of note 6(b) of the 1991 divorce reform law.
- [ ] Research newer advisory opinions and branch judgments on proof, abandonment of marital home, expert calculation and independent claims; classify branch judgments separately.


## Spousal maintenance, iddah, tamkin and nushuz — 2026-12-04
- [x] Add a Persian legal dossier for Civil Code arts.1106–1112, 1115 and 1129 and Family Protection Act arts.47 and 53.
- [x] Record advisory opinions 7/1400/776, 7/1400/788, 7/1400/1434, 7/98/979, 7/1400/1145, 7/1403/863 and 7/1402/293.
- [x] Add unification opinion 716 with a clear scope limitation: it concerns contractual divorce agency, not a general maintenance rule.
- [x] Add structured JSON records and a case-analysis checklist.
- [ ] Attach official gazette statutory texts and official copies of advisory opinions and unification opinion 716.
- [ ] Research newer opinions on right of retention, separate residence, fear of harm, iddah and maintenance claims.


## Judicial divorce, hardship, delegation and remarriage — 2026-12-04
- [x] Add a Persian dossier for Civil Code arts.1119, 1129, 1130 and 1133 and Family Protection Act arts.20, 29, 56 and 58.
- [x] Add a structured map of the twelve common marriage-deed conditions, with a warning to verify the signed deed verbatim.
- [x] Record advisory opinions 7/98/1168 and 7/99/744 and unification opinion 716 with scope limitations.
- [x] Add JSON records and a practical case-analysis checklist.
- [ ] Verify official text and amendments of Family Protection Act 1975 art.16 and the continued force of each ground for remarriage permission.
- [ ] Attach official gazette text of unification opinion 716 and official advisory opinion copies.
- [ ] Compare the twelve printed conditions against the current official marriage deed form and collect newer relevant case law.


## Annulment, rescission, fraud and defects in marriage — 2026-12-04
- [x] Add Persian dossier for Civil Code arts.1062–1070, 1098–1101, 1120–1128 and 1131–1132, with related capacity/fraud provisions.
- [x] Distinguish voidness, non-effectiveness pending ratification, rescission, fraud and breach of a stipulated description.
- [x] Record advisory opinions 7/99/930, 7/1400/34 and 7/99/327 with non-binding status and verification caveats.
- [x] Record unification opinion 741 with a narrow, fact-specific scope note.
- [x] Add practical evidence checklist and JSON records.
- [ ] Attach official gazette copy of unification opinion 741 and official copies of advisory opinions.
- [ ] Reconcile all cited Civil Code provisions against the official consolidated text and research newer decisions on art.1131 urgency and post-consummation effects.


## Permanent and temporary marriage, mahr, duration and registration — 2026-12-04
- [x] Add Persian dossier covering Civil Code arts.1075–1082, 1087–1099, 940, 1113 and 1152–1155.
- [x] Explain differences in validity where mahr is omitted, inheritance, maintenance, expiry and waiver of temporary-marriage duration.
- [x] Cover Family Protection Act arts.20, 21 and 49 and Civil Registration Act arts.32–34.
- [x] Record advisory opinion 7/1401/501 and Administrative Justice Court General Board decision 1708 with verification caveats.
- [x] Add practical case checklist and structured JSON.
- [ ] Attach official copy of decision 1708 and original advisory opinion 7/1401/501.
- [ ] Verify current consolidated Civil Registration Act and implementing registration regulations; research decisions on disputed permanent/temporary classification, unregistered marriage proof and partial waiver of duration.


## Marriage impediments and statutory requirements — 2026-12-04
- [x] Add Persian dossier for Civil Code arts.1034–1061, identifying repealed arts.1036, 1039 and 1042.
- [x] Cover engagement, gifts, minimum age and court assessment, guardian permission, consanguinity, breastfeeding kinship, affinity, marriage during iddah, permanent prohibitions, religious impediments and foreign-national marriage.
- [x] Cover Family Protection Act 2011 arts.4, 50 and 56; continuing effect of Family Protection Act 1975 art.16 and first part of art.17, subject to repeal/consistency analysis.
- [x] Record advisory opinions 2302/7, 4023/7, 7/92/653 and 7/96/1576, with non-binding status and source caveats.
- [x] Record the 1993 personal-status statute and the 1963 unification opinion 37 adopted by that statute.
- [x] Add case checklist and structured JSON.
- [ ] Attach official consolidated Civil Code and official copies of advisory opinions.
- [ ] Verify current administrative procedure for permits involving foreign nationals and collect verified decisions on breastfeeding kinship, iddah, art.1043 and second marriage.


## Spousal rights and duties after marriage — 2026-12-04
- [x] Add Persian research dossier for Civil Code Articles 1102–1119: good conduct, mutual cooperation, family headship, maintenance, residence, employment, financial independence, and marriage conditions.
- [x] Cross-reference Family Protection Act Articles 20, 21, 29, 47 and 53.
- [x] Explain maintenance in permanent/temporary marriage, nushuz and lawful excuses, separate residence for fear of harm, and the distinction between civil maintenance claims and criminal non-maintenance.
- [x] Add practical claim/evidence matrix and structured JSON dataset.
- [x] Avoid adding unverified precedent/advisory-opinion identifiers; mark topic-specific case-law research as pending.
- [ ] Compare Civil Code Articles 1102–1119 against official Gazette images and current official consolidated text, including amendments to Articles 1107 and 1110.
- [ ] Retrieve and verify official full texts of advisory opinions and relevant precedents on Articles 1108, 1115, 1117, 1118 and 1119.


## Parentage, paternity denial, farash presumption and DNA — 2026-12-04
- [x] Add Persian dossier for Civil Code Articles 1158–1167 on legal parentage, farash presumption, denial of paternity, two-month period, shubha intercourse and child born of zina.
- [x] Cross-reference Civil Code Articles 1273–1281 on acknowledgment and Civil Registration Act Articles 16–17.
- [x] Record advisory opinions 1/94/7 (case 2232-59-93) and 7/98/708 as non-binding, with source links and scope cautions.
- [x] Record Unity Precedent 617 (1376/04/03) narrowly on inheritance consequences under Civil Code Article 884; official full-text collation remains pending.
- [x] Explain DNA evidence alongside farash, acknowledgment, statutory admissibility periods and official civil-status records; keep branch judgments separate from binding precedent.
- [x] Add structured JSON dataset and case-evidence checklist.
- [ ] Verify Civil Code Articles 1158–1167 and 1273–1281 against Official Gazette images and current official consolidated text.
- [ ] Retrieve issuing-authority originals of the advisory opinions and official full text of Unity Precedent 617.
- [ ] Review latest Civil Registration Act amendments and collect full-text branch judgments on DNA, farash and civil-status correction.


## Child custody, guardianship, curatorship and minors' rights — 2026-12-04
- [x] Add Persian dossier for Civil Code Articles 1168–1179 on custody, best interests, parental care, risk and visitation.
- [x] Cover Articles 1180–1194 on paternal grandfather/father guardianship, judicial intervention, trustee and testamentary guardianship.
- [x] Cover Articles 1195–1206 on relatives' maintenance and Articles 1207–1256 on minority, incapacity, growth and curatorship.
- [x] Cross-reference Family Protection Act 2011 Articles 7 and 40–47, Child and Adolescent Protection Act 1399, and the Affairs of Hesbi Act.
- [x] Record amendments to Civil Code Articles 1173 and 1184 and advisory opinion 7/1401/26 as non-binding.
- [x] Add practical evidence checklist and structured JSON dataset; distinguish custody, guardianship, trusteeship and curatorship.
- [ ] Verify all Civil Code provisions and amendments against Official Gazette images and current official consolidated text.
- [ ] Verify the complete current Affairs of Hesbi Act and relevant implementing rules.
- [ ] Retrieve official full texts of advisory opinions and research verified unification precedents on custody, guardianship and curatorship.


## Capacity, legal incapacity and transactions of incapacitated persons — 2026-12-04
- [x] Add dedicated Persian dossier distinguishing capacity to enjoy rights from capacity to exercise rights.
- [x] Explain minority, prodigality, permanent/intermittent insanity and proof of financial maturity under Civil Code Articles 1207–1217.
- [x] Map the different legal effects of transactions: void acts of minors, gratuitous acquisitions by discerning minors, acts during insanity, lucid intervals and voidable/non-effective transactions of prodigals.
- [x] Cross-reference Civil Code Articles 190, 191, 195, 210–212, 956–958, 1180–1184 and 1235–1247; Affairs of Hesbi Articles 70–73 and 79–87.
- [x] Record Unity Precedent 30 (1364/10/03) on proof of maturity for financial acts after puberty.
- [x] Record Unity Precedent 668 (1383/07/14) narrowly on admissibility of an insolvency claim for diya by a person under 18; do not generalize it to all transactions.
- [x] Add practical litigation checklist and link to the prior child custody/guardianship dossier.
- [ ] Verify the full texts and dates of both precedents against official publication.
- [ ] Verify all Civil Code amendments and current official consolidated text; gather official advisory opinions on maturity and transactions during lucid intervals.


## Inheritance, wills and estate administration — 2026-12-04
- [x] Add Persian dossier for Civil Code Articles 825–860 (wills) and 861–949 (inheritance).
- [x] Cover testamentary dispositions, revocation, one-third limit, legatee, executor and testamentary supervision.
- [x] Explain inheritance grounds, three kinship classes, estate debts and priority rights, impediments and heir shares.
- [x] Record the 1387/11/06 amendments to Civil Code Articles 946 and 948, repeal of Article 947, and the 1389/05/26 Article 946 proviso.
- [x] Cross-reference Affairs of Hesbi Act Articles 162–224 (preservation and inventory), 225–259 (acceptance/rejection and debts), 260–275 (liquidation), and 300 onward (partition).
- [x] Add a practical probate checklist and links to the child-capacity and guardianship dossiers.
- [ ] Verify all statutory text and amendments against official Gazette images and the current official consolidated text.
- [ ] Verify the current authority and procedure for inheritance certificates and tax/registry steps.
- [ ] Add verified Supreme Court unification precedents and advisory opinions on inheritance, wills and estate procedure; do not add unverified citations.


## Inheritance shares, exclusion (hajb), fixed portions and calculations — 2026-12-04
- [x] Add a companion article-by-article guide for Civil Code Articles 886–949.
- [x] Map exclusion from inheritance and reduction of fixed portions; explain fixed shares (half, quarter, eighth, two-thirds, third, sixth), residuary succession and return (radd).
- [x] Cover first-, second- and third-class heirs, representation by descendants, full/paternal/maternal siblings, grandparents, paternal/maternal relatives, spouses and special cases.
- [x] Add worked numerical examples for parents, children, spouse, maternal siblings and the surviving spouse as sole heir.
- [x] Apply amended Article 946: surviving wife receives a share in movable assets in kind and a share of the value of immovable assets; note deleted Article 947 and amended Article 948.
- [x] Add structured JSON examples and link the guide to the main inheritance/estate dossier.
- [ ] Verify Article 912 and Articles 931–935 against official Gazette scans and the official consolidated text.
- [ ] Add verified Supreme Court unification precedents and advisory opinions on inheritance shares, exclusion, Article 936 and the surviving wife's share.
- [ ] Validate complex calculations against the complete family tree and estate-specific facts before using in pleadings.


## Landlord–tenant law dossier — 2026-12-04
- [x] Add a comparative dossier for the Landlord and Tenant Acts of 1356, 1362 and 1376.
- [x] Distinguish the scope of residential and commercial tenancies and preserve the transitional rule in Article 11 of the 1376 Act.
- [x] Explain eviction grounds and business goodwill rights (حق کسب یا پیشه یا تجارت) under the 1356 regime.
- [x] Explain the 1362 residential-tenancy regime and record amendments requiring further official collation.
- [x] Explain eviction, deposits and سرقفلی under Articles 1–11 of the 1376 Act.
- [x] Add the conditional temporal framework of Article 1 of the 2023/1403 Law on Compulsory Registration of Immovable Property Transactions for leases exceeding two years.
- [x] Record Advisory Opinion 7/1403/701 (1403/09/20) on the relationship between سرقفلی and حق کسب یا پیشه under the 1356 Act; treat it as non-binding.
- [ ] Verify the complete 1356 and 1362 texts, amendments and implementing regulations against official Gazette sources.
- [ ] Verify Supreme Court unification precedents on transfer to third parties, change of business, eviction and business goodwill.
- [ ] Confirm the official launch date of the Article 10 registration system before applying Article 1 of the 1403 registration law to a specific lease.
- [ ] Add model pleadings and defenses after precedent research is complete.


## Apartment ownership and building management dossier — 2026-12-04
- [x] Add the Apartment Ownership Act (1343) and its executive regulation (1347) in a consolidated research dossier.
- [x] Cover exclusive/common property, common expenses, assembly quorums, managers, insurance, transfer settlement, reconstruction and Article 10 bis collection procedures.
- [x] Add practical treatment of parking, storage, balconies/terraces, nuisance and damage claims, subject to title and subdivision documents.
- [x] Record Advisory Opinions 7/99/91 (1399/10/12) and 7/1401/1027 (1401/10/13), distinguishing the special enforcement route from direct judicial claims.
- [ ] Collate all statutory amendments and the complete executive regulation against Official Gazette / national legislation sources.
- [ ] Verify the full text and scope of Unification Precedent No. 12 dated 1360/03/16 before relying on it independently.
- [ ] Expand verified case law on parking, storage, common areas and nuisance.
- [ ] Reconcile current jurisdiction rules for claims concerning common expenses with the latest courts and dispute-resolution legislation.
- [ ] Add model notices, registration enforcement applications, charge claims and common-area remedies.


## Property registration, deeds and cadastre dossier — 2026-12-04
- [x] Add a consolidated research dossier for the Registration of Deeds and Property Act (1310), with focus on Articles 22, 24–25, 46–48, 70–73 and 105–117.
- [x] Cover the Partition and Sale of Co-owned Property Act (1357) and its registration procedure.
- [x] Cover the 2011 Act on Determining the Registration Status of Lands and Buildings without Official Deeds.
- [x] Cover the National Cadastre Act (1393).
- [x] Cover the 2023/1403 Compulsory Official Registration of Immovable Property Transactions Act, including Articles 1 and 10 and the transitional system.
- [x] Record the 1405/03/01 official launch announcement for the first phase of the Article 10 system and distinguish it from the immediate Article 1 effect for certain newly issued cadastral titles under Note 4.
- [ ] Collate all amendments to the 1310 Registration Act, related regulations and rules on conflicting title deeds against official sources.
- [ ] Verify full official texts of Supreme Court unification precedents relevant to Articles 22, 24, 25, 46–48 and 117.
- [ ] Add verified advisory opinions on supervisory board jurisdiction, title cancellation, conflicting titles and compulsory registration.
- [ ] Verify the separate launch announcement/date for the Article 10 system's coverage of other properties.
- [ ] Add model pleadings for title cancellation, deed registration, appeal against registration decisions, partition and sale of indivisible property.


## Municipal law, urban planning and building violations dossier — 2026-12-04
- [x] Add a consolidated dossier on the Municipal Act, focusing on Articles 55, 77, 99, 100 and 101.
- [x] Distinguish Article 100 building violations within city limits/urban boundaries from Article 99 jurisdiction outside approved city boundaries.
- [x] Cover municipal charges and service fees under Article 77, including the distinction between individual tax disputes and general municipal bylaw challenges.
- [x] Cover Article 101 urban land subdivision, Comprehensive and Detailed Plans, Article 5 Commission, public acquisition and agricultural land-use preservation.
- [x] Add judicial review and interim relief routes under the Administrative Justice Court Act, as amended in 1402.
- [x] Record selected precedents and advisory opinions with explicit flags where full official text remains to be checked.
- [ ] Collate the full amended Municipal Act and all Article 100 notes against Official Gazette sources.
- [ ] Verify full official texts and exact identifiers for precedents 121 (1385/03/07), 577 (1393/04/23), 646865 (1404/03/13), and the Article 99/100 general-board decision.
- [ ] Complete the current official case law on municipal charges, density, land-use changes and city council resolutions.
- [ ] Prepare model objections to Article 100 decisions, Article 77 claims, interim relief requests, municipal bylaw challenges and public-plan property compensation claims.


## Civil enforcement and third-party execution objections dossier — 2026-12-04
- [x] Add a dedicated research dossier for the Civil Judgment Enforcement Act, distinct from the existing Financial Judgments Enforcement Act dossier.
- [x] Cover enforcement orders, execution-unit authority, asset discovery and attachment, valuation, auction, third-party objections under Articles 146–147, and execution of specific acts/non-monetary judgments.
- [x] Cross-link the existing Financial Judgments Enforcement Law dossier for insolvency, installment plans, asset disclosure, debtor imprisonment, exit bans and exemptions; avoid duplicating its full text.
- [x] Record Unity Precedent 845 (1402/12/08) on effective auction defects and the admissibility of a challenge to the auction and transfer deed.
- [x] Record selected advisory-opinion leads with non-binding status and explicit primary-source verification flags.
- [ ] Compare the Civil Judgment Enforcement Act and all relevant amendments against Official Gazette images.
- [ ] Obtain issuing-authority originals for advisory opinions and official full text of Unity Precedent 845.
- [ ] Add verified precedent/opinion index on attachment priority, third-party claims, exemptions, valuation, auction and enforcement of non-monetary judgments.


## Commercial law, companies, negotiable instruments and bankruptcy — 2026-12-04
- [x] Add a dedicated research dossier for the Commercial Code 1311 and Joint Stock Companies Amendment Act 1347.
- [x] Map company forms, governance, directors' civil liability, shareholders, capital changes, dissolution and liquidation.
- [x] Cover bills of exchange, promissory notes, cheques, bankruptcy and the Bankruptcy Administration Act.
- [x] Add the 1403/11/15 Invalid Commercial Laws and Provisions Act repeal map, including the identified repealed provisions; full annex collation remains pending.
- [x] Record Unity Precedent 870 (1404/07/22) on unregistered Sayad cheques and Advisory Opinion 7/1402/261 on registered transfers and guarantee mechanics.
- [x] Cross-link the existing financial judgments enforcement, civil enforcement and property registration dossiers.
- [ ] Compare the full Commercial Code and 1347 amendment act article-by-article against Official Gazette images and current amendments.
- [ ] Complete the full repeal annex audit and mark historical/repealed provisions in structured records.
- [ ] Verify the current Cheque Issuance Act and all amendments against official publication and Bank Central instructions.
- [ ] Obtain official full copies of Unity Precedent 870 and all advisory opinions; expand verified case law on directors' liability, company dissolution, bankruptcy and negotiable instruments.
- [ ] Add article-level structured datasets for all currently effective provisions and a separate historical-text archive.


## Non-contentious matters, estate administration and guardianship — 2026-12-04
- [x] Add a separate research dossier for the Non-Contentious Matters Act 1319, guardianship provisions of the Civil Code, and related current jurisdiction rules.
- [x] Cover sealing and unsealing of estate, inventory, acceptance/rejection, liquidation, estate administration, unknown heirs, partition with absent/incapacitated heirs, and missing persons.
- [x] Cross-reference existing inheritance/wills and inheritance-share dossiers rather than duplicating substantive inheritance calculations.
- [x] Incorporate the 1402 Dispute Resolution Councils Act, Article 12(6), assigning certificate of heirs, estate inventory, sealing and unsealing to Peace Courts; distinguish this from the council's conciliation role.
- [x] Record Advisory Opinion 7/1400/1088 and Tehran Judiciary Circular 8485/106 dated 1403/12/22 with their non-binding/limited-scope status.
- [ ] Compare the full Non-Contentious Matters Act and Civil Code guardianship provisions against Official Gazette images and all amendments.
- [ ] Verify current local jurisdiction and operational establishment of Peace Courts in each judiciary district before using procedural templates.
- [ ] Obtain issuer-original copies of the advisory opinion and circular; expand verified case-law index on guardianship, curator conflicts, unauthorized transactions and missing persons.
- [ ] Add article-level JSON records for the complete Act and procedural deadlines, with explicit current/repealed/historical status.

## Islamic Penal Code: limits, qisas and diyat dossier — 2026-12-04
- [x] Add a dedicated research dossier for Books II–IV of the Islamic Penal Code 1392, with cross-links to Book I general criminal-law principles.
- [x] Map the four-book structure and core practice checklists for hudud, qisas and diyat.
- [x] Cover attribution, causation, direct/perpetrator liability, qisas conditions, rights-holders, waiver/settlement, diyat/ارش, medical expert evidence, payment deadlines and yawm al-ada.
- [x] Record selected Unity Precedents 815 (1400/08/18), 864 (1404/03/20) and 869 (1404/06/25), and cross-reference 781 (1398/06/26), with explicit official-copy verification flags.
- [x] Add structured JSON source manifest and precedent records.
- [ ] Verify the full current statute text, every amendment and repeal against Official Gazette images and the national legislation database.
- [ ] Obtain official publication images/full texts for the selected Unity Precedents and expand the precedent index by each statutory chapter.
- [ ] Add verified advisory opinions with issuing-authority originals; advisory opinions must remain clearly distinguished from binding Unity Precedents.
- [ ] Build article-level structured records for all current provisions and a separate historical/amended-text archive.

## Criminal Procedure Code research dossier — 2026-12-04
- [x] Add a dedicated end-to-end procedural map from crime discovery and prosecution through preliminary investigation, trial, remedies and execution.
- [x] Cover defense guarantees, jurisdiction, direct-to-court exceptions, prosecutorial decisions, detention and other precautionary measures, objections to orders, appeals and enforcement.
- [x] Add structured key-article index for Articles 79, 80, 270–278, 285, 302, 306, 311, 340, 427–428 and 471.
- [x] Record Unity Precedents 754 (1395/08/25), 833 (1402/04/27) and 863 (1404/03/20), and Advisory Opinion 7/1402/754 (1402/10/04), with binding/non-binding status and official-copy verification flags.
- [x] Add Markdown research dossier and structured JSON manifest.
- [ ] Transcribe the complete current text of the Code article-by-article and reconcile all notes, amendments and repeals against Official Gazette images and the national legislation database.
- [ ] Obtain official Gazette copies of the selected Unity Precedents and issuer-original Advisory Opinion 7/1402/754.
- [ ] Expand the precedent and advisory-opinion index by each procedural stage, including arrest, counsel, digital evidence, jurisdiction, detention, appeals and execution.
- [ ] Add article-level version history and effective-date metadata before presenting the dataset as a consolidated current law.


## Phase 26 — Islamic Penal Code, Book Five: Ta'zirat and deterrent punishments — 2026-12-04
- [x] Add a dedicated Persian research dossier for the 1375 Book Five, covering public security, dignity and liberty, bodily integrity, property, forgery and cybercrime.
- [x] Map key provisions and cross-references to the General Part of the 2013 Islamic Penal Code, Criminal Procedure Code, the 1399 reduction law, the 1403 amendment to Article 104, the 1367 aggravation law and the 1388 Computer Crimes Act.
- [x] Flag the 1399 changes to Articles 614, 621 and 677, repeal of Article 666, and the 1403 removal of fraud, illegal transfer of property and specified theft offences from the Article 104 list of privately prosecutable offences.
- [x] Add a structured JSON manifest, analytical checklist and source/verification metadata.
- [ ] Verify the complete current Book Five text and every amendment/repeal article-by-article against Official Gazette images and the national legislation database.
- [ ] Add verified Unity Precedents by offence category; do not add unverified case numbers or confuse ordinary chamber judgments with Unity Precedents.
- [ ] Obtain issuer-original advisory opinions, including complete text and conclusion of Advisory Opinion 7/1403/752 (1404/01/17), and preserve their non-binding status.
- [ ] Build a separate consolidated-text archive and article-level amendment/effective-date history before describing this dossier as current consolidated law.


### Phase 26 supplementary update — advisory opinions and precedents — 2026-12-04
- [x] Add Advisory Opinions 7/1403/752 (1404/01/17), 7/1403/319 (1403/11/07) and 7/1402/953 (1402/11/29), with non-binding status and issuer-original verification flags.
- [x] Record the temporal effect of the 1403 Article 104 amendment on pre-amendment offences, including limitation, offence grading, jurisdiction, withdrawal/request to discontinue, suspension of prosecution and exemption from punishment.
- [x] Add distinctions among defamation (Article 697), falsehood publication (Article 698), cyber falsehood publication (Article 746), threat (Article 669) and insult (Article 608).
- [ ] Obtain issuer-original copies of all three advisory opinions and verify their complete text.
- [ ] Continue official archive research for directly relevant Unity Precedents on fraud, breach of trust, forgery, threat, defamation and falsehood publication; no unverified precedent was inserted.


### Phase 27 — Thematic criminal precedents: fraud, illegal transfer and breach of trust — 2026-12-04
- [x] Add Unity Precedent 594 (1373/09/01) on the penalty applicable to illegal transfer of another's property deemed fraud under the 1308 Act; official-copy verification remains pending.
- [x] Add Advisory Opinions 7/1401/625 and 7/1401/1348 on multiplicity and the distinction between deeming conduct to be fraud and merely borrowing fraud's penalty.
- [x] Add Advisory Opinions 7/1400/411 and 7/1400/1611 on the contractual/legal/customary entrustment relationship and misuse/non-return of checks under Article 674.
- [x] Add Advisory Opinion 7/1404/170 as a research lead on multiplicity between traditional and computer fraud; full issuer-original review remains pending.
- [x] Review Advisory Opinion 7/1403/332 against 7/1403/752; available full secondary texts are consistent on non-retroactivity of the 1403 Article 104 amendment for pre-amendment conduct.
- [ ] Obtain official Gazette/official collection copy of Unity Precedent 594 and issuer-original copies of the advisory opinions added in this phase.
- [ ] Continue targeted official archive search for Unity Precedents on fraud, breach of trust, forgery and illegal transfer; keep ordinary chamber judgments separate.


### Phase 28 — Thematic criminal precedents: forgery and use of forged documents — 2026-12-04
- [x] Add Unity Precedent 624 (1377/01/18) on the independence of use of forged documents from forgery, expressly limiting its direct statutory context to the Armed Forces Crimes Act provisions considered; official Gazette image pending.
- [x] Record historical General Assembly ruling 1188 (1336/03/30) as a separate research lead on use by the forger, with classification and official-copy verification caution.
- [x] Add Advisory Opinions 7/1405/167, 1450/99/7, 7/96/2466, 7/1400/1013, 7/1400/547 and 7/4288, all marked non-binding and issuer-original verification pending.
- [x] Add an evidence checklist covering document type, fraudulent intent, potential harm, moral forgery, knowledge of falsity, use, expert examination and multiplicity.
- [ ] Obtain official Gazette/official collection copies for Unity Precedents 624 and 1188 and issuer-original copies for all advisory opinions.
- [ ] Verify the current text and amendment history of Articles 523–536, especially the applicable penalties and Article 104 status, against official sources.


### Phase 29 — Thematic criminal precedents: threat, defamation, falsehood publication and online dignity offences — 2026-12-04
- [x] Map Articles 668, 669, 697, 698, 744, 745 and 746, with adjacent offences under Articles 608 and 641.
- [x] Add Advisory Opinion 7/1402/1092 on single-recipient publication, written medium under Article 698, and the distinct elements/complaint status of Articles 698 and 746.
- [x] Add older Advisory Opinion 7/1398/589 as a conflicting view on Article 746; flag the later 7/1402/1092 opinion and the current 1403 amendment to Article 104.
- [x] Add Advisory Opinion 7/99/1990 distinguishing threat as an independent offence under Article 669 from threat as a mode of aiding/abetting under Article 126.
- [x] Add a practical evidence checklist for messages, audio/video, attribution, metadata, forensic review, intent and multiplicity.
- [ ] Obtain issuer-original copies of all advisory opinions and official Gazette/official consolidated texts of the relevant articles.
- [ ] Search official archives for directly relevant Unity Precedents; do not classify ordinary chamber judgments or unrelated procedural rulings as Unity Precedents.


### Phase 30 — Thematic criminal law research: crimes against persons and bodily integrity — 2026-12-04
- [x] Map Islamic Penal Code 2013 Articles 289–293 on classification of bodily crimes and intentionality, and the core rules on qisas, bodily injury and diyat.
- [x] Add Unity Precedent 808 (1399/12/05) on aggregation of multiple intentional bodily injuries for the Article 428 cassation threshold; expressly limit its holding to procedural review.
- [x] Add Advisory Opinions 7/1400/1104, 7/99/1283 (including majority and minority views), and 7/1403/196 as non-binding research authorities.
- [x] Add a practical checklist for intent, causation, forensic evidence, qisas of limbs, diyat overlap, public prosecution and jurisdiction.
- [ ] Obtain official Gazette/official database copy of Unity Precedent 808 and issuer-original copies of all advisory opinions.
- [ ] Verify all current amendments to Articles 612, 614 and 615 and the complete current texts of the qisas/diyat books against official sources.
- [ ] Build a separate full-text, article-by-article consolidated archive for Books Three and Four before describing them as officially consolidated.


### Phase 31 — Thematic criminal law research: property offences and possession — 2026-12-04
- [x] Map theft and receiving stolen property (Articles 651–667), destruction/arson (Articles 675–689), and criminal unlawful possession/interference (Article 690).
- [x] Flag express repeal of former Article 666 by Article 15 of the 1399 Reduction of Imprisonment Punishments Act.
- [x] Add Unity Precedent 799 (1399/07/15) on each co-thief's restitution liability, with equal allocation if individual proceeds cannot be identified.
- [x] Record Unity Precedent 10 (1355/07/21) as a scoped authority on malicious destruction of jointly owned property, pending official text verification.
- [x] Add six non-binding advisory opinions on Article 690 ownership/standing, civil-criminal possession distinctions, jointly owned property, and Article 677 destruction by positive act and valuation.
- [x] Add a practical checklist separating theft, receiving stolen property, destruction, civil possession actions and criminal Article 690 claims.
- [ ] Obtain official Gazette/official collection copies of Unity Precedents 799 and 10 and issuer-original copies of all advisory opinions.
- [ ] Verify current penalties and amendments to Articles 651–667, 675–690, including the 1399 repeal/amendments, against official sources.


### Phase 32 — Economic offences and offences against public property — 2026-12-04
- [x] Map the Intensification Act provisions on unlawful acquisition, bribery, embezzlement and multi-person networks, alongside Penal Code Articles 588–595 and 603–606.
- [x] Record Unity Precedent 571 (1370/11/01) on jurisdiction for bribery and the limited effect of network aggravation.
- [x] Add Advisory Opinions 7/1403/1034, 7/98/1938, 7/1401/511, 7/1400/1460 and 7/97/2756; flag the apparent interpretive tension on Article 4 network liability.
- [x] Map Money Laundering Act 2007 as amended in 2018, including source offence, proceeds, knowledge, concealment and confiscation distinctions.
- [x] Flag 1403 adjustment of monetary thresholds under Articles 3 and 5; do not apply obsolete original nominal figures without checking the applicable adjustment instrument.
- [x] Add checklist distinguishing restitution, confiscation of proceeds, fine, forfeiture and compensation.
- [ ] Obtain official Gazette/official consolidated copies of Unity Precedent 571 and all advisory opinions.
- [ ] Verify the 1403 monetary adjustment instrument and current consolidated text of the Money Laundering Act against official sources.
- [ ] Resolve Article 4 network scope against full original texts and any later binding precedent.


### Phase 33 — Banking, currency, smuggling, economic disruption and tax crimes — 2026-12-04
- [x] Map the amended Anti-Smuggling of Goods and Currency Act, including Articles 1, 2, 2 bis, 18, 44, 47, 50, 57–63.
- [x] Add Unity Precedents 736 (1393/09/04) and 785 (1398/10/10); retain 676 (1384/03/10) as a historical jurisdiction rule only.
- [x] Add Advisory Opinion 7/1401/395 (1401/06/19) on non-repatriation of currency commitments and the temporal boundary between regulatory violation and later criminalization.
- [x] Map the Economic Disruption Act 1369 and later amendments, including the 1403 amendment connected with the Seventh Development Plan and large bank facilities.
- [x] Map Central Bank Act 1402, Direct Taxes Act Articles 274–277, VAT and taxpayer-systems laws as related frameworks.
- [x] Distinguish criminal smuggling from regulatory violations, bank supervision breaches from crimes, and tax offences from tax non-compliance.
- [ ] Obtain official Gazette copies and perform article-by-article consolidation for the laws and precedents.
- [ ] Expand precedent and advisory-opinion research on banking offences, tax crimes, and economic disruption.


### Phase 34 — Cybercrime, privacy and electronic evidence — 2026-12-04
- [x] Map the Computer Crimes Act 1388 and its corresponding Penal Code numbering (Articles 729–782).
- [x] Map Criminal Procedure Code Articles 664–687 on preservation, production, search, seizure, interception and admissibility of electronic evidence.
- [x] Add Advisory Opinions 7/1401/1308 (VPN preparation/use is not criminal per se) and 7/99/1494 (Article 741 computer-related fraud is distinct from traditional fraud for Article 4 of the Intensification Act).
- [x] Record selected non-binding judicial decisions separately from binding Unity Precedents.
- [x] Add privacy, personal data, chain-of-custody, metadata, forensic imaging and hash-verification checklist.
- [ ] Obtain official Gazette / official issuer copies and verify all amendments and fine adjustments.
- [ ] Expand research on privacy offences, electronic evidence exclusion/weight, intermediary liability and cross-border/cloud evidence.


### Phase 35 — Public morality, privacy and family-related offences — 2026-12-04
- [x] Map Penal Code Book Five Articles 637–648, 668–669 and cybercrime Articles 744–746.
- [x] Record repeal of Articles 642, 645 and 646 by the Family Protection Act 1391.
- [x] Add Advisory Opinion 7/1403/694 on the content-based assessment of text messages/calls under Article 637.
- [x] Add Advisory Opinion 7/1401/70 on the meaning of private images under Article 745.
- [x] Map Child and Adolescent Protection Act 1399 Articles 17–22, including identity and privacy protections.
- [x] Distinguish harassment, threat, extortion, coercion to sign documents, professional secrecy and non-consensual publication.
- [ ] Obtain official issuer copies and Gazette consolidation; expand verified case-law research.


### Phase 36 — Narcotics, psychotropic substances and precursors — 2026-12-04
- [x] Map the Anti-Narcotics Law 1367/1376 and key amendments, including Article 45 added in 1396.
- [x] Add Unity Precedents 738, 772, 783 and 846 on multiplicity, Article 442 reduction, Article 45 reduction basis and sentencing-stage mitigation.
- [x] Add Advisory Opinions 7/96/3094, 7/96/2859, 7/99/1841 and 7/1402/231.
- [x] Distinguish narcotics, non-pharmaceutical industrial psychotropics, precursors, paraphernalia, proceeds and instrumentalities for confiscation analysis.
- [x] Map court jurisdiction, sentencing proportionality, recidivism, electronic monitoring, treatment and evidentiary chain of custody.
- [ ] Obtain official Gazette/issuer-original copies and complete article-by-article consolidation.


### Phase 37 — Human trafficking, child exploitation and corporate criminal liability — 2026-12-04
- [x] Map the Anti-Human Trafficking Act 1383 Articles 1–8, including consent exceptions, cross-border conduct, specific purposes, penalties, public officials and confiscation.
- [x] Record repeals affecting Article 3 provisos: Child and Adolescent Protection Act 1399 Article 51 and Reduction of Imprisonment Act 1399 Article 115.
- [x] Map Child and Adolescent Protection Act 1399 Articles 8–24, including sexual/economic exploitation, child sale, trafficking, organ trafficking, reporting, confidentiality, aggravation and confiscation.
- [x] Add Advisory Opinions 7/98/28, 7/98/973, 7/99/1982 and 7/1402/716 on legal-person liability and criminal procedure.
- [x] Map Penal Code Articles 20–22 and 143 and Criminal Procedure Code Articles 688–696 for legal entities.
- [x] Distinguish child organ trafficking from the narrow post-mortem/brain-death organ donation framework.
- [ ] Obtain official Gazette and issuer-original copies; verify any later amendments and implementing regulations.


### Phase 38 — Public health, environment, waste and food safety — 2026-12-04
- [x] Map Taazirat Article 688 and distinguish technical agency assessment from judicial determination.
- [x] Map Waste Management Act 1383, including medical/special waste, producer responsibility, Articles 13–20 and 1403 adjustment of Article 16 fines.
- [x] Map Clean Air Act 1396, including Articles 12–17, 20, 29–32 and 1403 amendment to Article 29.
- [x] Add Food and Beverage Act Article 13 cross-reference and evidence-preservation checklist.
- [x] Add three non-binding advisory opinions: 7/1403/735, 7/98/947 and 7/1404/264.
- [ ] Obtain Official Gazette images and national legislation database confirmation for laws, amendments and adjusted fine schedules.
- [ ] Obtain issuer-original copies of the three advisory opinions; continue searching for directly relevant Unity Precedents.


### Phase 39 — Medical professional liability, malpractice, pharmaceuticals and medical devices — 2026-12-04
- [x] Map Islamic Penal Code Articles 145, 158, 289–295, 492, 495–497 and 616 for fault, lawful treatment, causation and physician/assistant liability.
- [x] Add Unity Precedent 804 (1399/10/02) on injuries arising during medical treatment, with a carefully limited holding.
- [x] Map Medical Council Act Articles 28–38 and distinguish disciplinary jurisdiction, judicial expertise, criminal adjudication and civil compensation.
- [x] Map Civil Liability Act Articles 1–2 and 11–14 for physicians, public institutions, employers and multiple tortfeasors.
- [x] Map Medical and Pharmaceutical Affairs Act 1334, licensing, technical responsibility, and regulated manufacture/import/distribution of medicines and devices.
- [x] Add evidence checklist for informed consent/discharge, clinical records, expert causation, drug traceability and professional licensing.
- [ ] Obtain Official Gazette/official collection copy of Unity Precedent 804 and verify the complete current texts of all mapped laws and amendments.
- [ ] Verify the number and issuer-original text of the 1405 advisory opinion reported in the press about informed medical discharge; do not cite it as a numbered opinion until authenticated.
- [ ] Expand verified advisory opinions on malpractice, prescription errors, medical causation, expert evidence, counterfeit medicines and medical-device offences.


### Phase 40 — Financial institution supervision, certified auditors and insurance-sector liability — 2026-12-04
- [x] Avoid duplication of tax crimes and economic/banking topics already covered in Phase 33; add only tax disciplinary cross-references.
- [x] Map Central Bank Act 1402 Articles 21–26 on supervisory/disciplinary enforcement against regulated entities, managers and influential shareholders.
- [x] Map Central Bank Act Articles 36–42 on monetary/banking crimes, unlicensed activity, knowingly providing services to unlicensed operators, advertising, false news, management qualification and suspicious-account controls.
- [x] Map Certified Public Accountants Act 1372 and AML Executive Regulation Articles 42, 46 and 135 for audit and suspicious-transaction reporting duties.
- [x] Map Central Insurance and Insurance Activities Act 1350 Articles 1–4 and 63–66, including director disqualification and conditional joint liability under Article 65.
- [x] Add practical distinction matrix and evidence checklist for disciplinary, civil, administrative and criminal pathways.
- [ ] Verify Official Gazette copies, effective dates, amendments and consolidated versions of the Central Bank Act, Certified Public Accountants Act and Insurance Act.
- [ ] Verify the official publication date and consolidated text of 1404 amendments to the AML Executive Regulation.
- [ ] Continue research for directly relevant verified Unity Precedents and issuer-original advisory opinions on audit/insurance-sector criminal liability.


### Phase 41 — Corporate law, governance and director/shareholder liability — 2026-12-04
- [x] Map the 1347 amendments to the Commercial Code on board composition, director/CEO powers, related-party transactions (Articles 129–131), director loans and competition (Articles 132–133), and civil liability (Articles 142–143).
- [x] Map financial statements, distributable profits and fictitious-profit safeguards under Articles 232–240; do not treat every accounting or governance breach as a crime.
- [x] Map Commercial Code Articles 412–417 and 541–554 on suspension, culpable bankruptcy and fraudulent bankruptcy; historic penalty provisions require reconciliation with later criminal legislation.
- [x] Add binding Unity Precedent 856 (1403/10/04) on the validity of an articles-of-association consent requirement for transfer of shares in a private joint-stock company; official Gazette copy pending.
- [x] Add cross-references to the Companies Registration Act 1310 and Securities Market Act 1384 without duplicating earlier banking, economic and general fraud/forgery coverage.
- [x] Add a practical checklist separating civil, registration/regulatory and criminal liability.
- [ ] Verify official Gazette copies and current consolidated text of the 1347 Companies Act amendments, Commercial Code and Companies Registration Act.
- [ ] Reconcile current penalties and later amendments affecting Commercial Code Articles 543 and 549 onward.
- [ ] Obtain and archive the Official Gazette copy of Unity Precedent 856 and search for directly relevant issuer-original advisory opinions; do not add unverified opinions.


### Phase 42 — Commercial contracts, agency, brokerage, commission agency and carriage — 2026-12-04
- [x] Map Commercial Code Articles 335–356 on brokerage, 357–376 on commission agency and 377–394 on carriage.
- [x] Map Civil Code Articles 219–230 on contractual obligations/damages and 656–683 on agency.
- [x] Add binding Unity Precedent 29 (1363/08/28) on carrier liability and the limits of claims against a commercial agent; printed reproduction checked, Official Gazette copy pending.
- [x] Add non-binding Advisory Opinion 7/98/209 (1398/09/05) on adding a second agent and the need for acceptance where the first agent's authority is restricted; issuer original pending.
- [x] Highlight Commercial Code Article 391's notice rule for non-apparent damage and Article 393's one-year limitation period, subject to special carriage regimes.
- [x] Add a practical checklist distinguishing brokerage, commission agency, carriage, agency and contractual damages from criminal offences.
- [ ] Obtain the Official Gazette copy of Unity Precedent 29 and issuer-original copy of Advisory Opinion 7/98/209.
- [ ] Verify the current consolidated text and amendments of the Commercial Code and Civil Code against official databases.
- [ ] Reconcile special domestic/international carriage laws and conventions with the general Commercial Code rules.


## Inheritance dossier audit and current-source update (2026-12-04)
- [x] Verify the two existing inheritance dossier pairs: the main wills/estate/procedure dossier and the hejb/furud/share-calculation dossier.
- [x] Correct and complete the Article 912 summary from the available consolidated Civil Code text; official Gazette image comparison remains pending.
- [x] Add current inheritance-certificate procedure under بند «ث» ماده ۱۱۳ برنامه هفتم and the 1403/12/26 executive regulation; distinguish Civil Registry issuance, administrative objection, judicial review, and separate contentious claims.
- [x] Add advisory opinions 7/1404/78, 7/1404/573, 7/1404/647 and 7/1404/344 (the last opinion is dated 1405/05/18, while its serial number remains 7/1404/344).
- [x] Add advisory opinions 7/1400/1279 and 7/1403/880 on the spouse's share in immovables and enforcement.
- [ ] Verify all Civil Code and Non-Contentious Matters Law provisions against Official Gazette images / authoritative consolidated text.
- [ ] Verify inheritance tax, registration and operational Civil Registry procedures against current primary sources.
- [ ] Add only directly relevant, fully verified Unity Precedents; no new binding Unity Precedent was established in this audit.


## Inheritance: further case-law and tax audit (2026-12-04)
- [x] Add binding Unity Precedent 54 (1351/10/13) on ordinary wills acknowledged by some heirs; flag Official Gazette image verification as pending.
- [x] Add non-binding Advisory Opinion 7/1403/800 (1403/10/23) distinguishing estate partition from a claim for inheritance share and addressing the surviving spouse's claim to immovables.
- [x] Add non-binding Advisory Opinion 7/1402/527 (1402/09/05) on disputed estate assets, proof of ownership, and validation of an ordinary will.
- [x] Add the Tax Administration circular dated 1405/05/31: no separate tax on partition among heirs, while later transfers may be taxed under the relevant rules.
- [ ] Verify Unity Precedent 54 and the tax circular against Official Gazette / primary official scans.
- [ ] Complete review of all post-Aban 1404 inheritance-tax circulars and applicable date-of-death rules.


## Inheritance final substantive pass: debts, acceptance/rejection, liquidation and wills (2026-12-04)
- [x] Add Civil Code Arts. 868-871 and Non-Contentious Matters Act Arts. 225-229 on priority of estate expenses, secured rights, debts and wills; non-effectiveness of heir transactions before payment/creditor consent.
- [x] Add creditor priority, mortgagee priority, maturity of deferred debts, creditor actions and heir liability (Arts. 226-229, 330-339).
- [x] Add estate inventory, express/implied acceptance, rejection, one-month time limits, acceptance by inventory, mixed acceptance/rejection, and liquidation (Arts. 206-224, 241-275, 340).
- [x] Add will forms, formal requirements, extraordinary wills, filing after death, and ordinary will acknowledgment (Non-Contentious Matters Act Arts. 276-296; Civil Code Arts. 825-860).
- [x] Add non-binding advisory opinions 2302/7 (1365/04/22) and 1061/7 (1370/02/27).
- [x] Add practical inheritance case checklist and connect share calculations to the net estate after liquidation.
- [ ] Official Gazette image collation for all cited statutes and Unity Precedent 54 remains pending.


## Inheritance: transitional certificate and tax-circular audit (2026-12-04)
- [x] Add non-binding Advisory Opinion 7/1404/230 (1404/06/29): applications filed with judicial service offices before 1404/05/03 generally remain with the court; distinguish them from legacy death notices not previously filed in court under Article 20 of the executive regulation.
- [x] Identify the reproduced Tax Administration Circular No. 43/200/1405 dated 1405/05/31 on no separate tax for partition among heirs, while distinguishing subsequent transfers.
- [x] Keep the tax-law current-verification flag open because date-of-death rules and the official circular scan have not been collated.
- [ ] Obtain the official Tax Administration copy/scan of Circular 43/200/1405.
- [ ] Compare the 1403/12/26 inheritance-certificate executive regulation with the Official Gazette version and verify later amendments.
- [ ] Compare Unity Precedent 54 with an Official Gazette or Supreme Court archive copy.


## Inheritance: Articles 930–935 third-class heirs detailed pass (2026-12-04)
- [x] Review full text of Civil Code Articles 930–935 against a consolidated text with links to Qavanin and a secondary PDF reproduction.
- [x] Add detailed distinctions for paternal uncles/aunts (a'mam) and maternal uncles/aunts (akhwal), full/paternal/maternal half relationships, and the specific 1/6 and 1/3 allocations.
- [x] Add worked numerical examples for Articles 931, 932, and 935; distinguish the 2:1 rule in the paternal branch from equal division in the maternal branch.
- [x] Update the inheritance calculation JSON and the main inheritance dossier cross-reference.
- [ ] Compare the full text of Articles 930–935 with official Gazette images / official consolidated legislation.
- [ ] Review Article 936's narrow cousin exception and its interaction with spouse inheritance under Article 938.


## Inheritance: Civil Code Articles 931-935 detailed review (2026-12-04)
- [x] Add detailed article-by-article explanation for paternal uncles/aunts and maternal uncles/aunts.
- [x] Clarify the distinction between one-sixth/one-third of the whole estate under Articles 932 and 934 and one-sixth/one-third of the relevant branch share under Article 935.
- [x] Add an exact-fraction worked example for Article 935 and calculator implementation notes.
- [x] Update the calculation dossier's article map and verification metadata; secondary full-text collation completed.
- [ ] Collate the official Gazette image for Articles 931-935.
- [ ] Review Articles 936-939, including the narrow paternal-cousin exception and representation by descendants.


## Inheritance: Civil Code Articles 936-939 detailed review (2026-12-04)
- [x] Add the narrow Article 936 exception for one full-blood paternal cousin against one sole paternal-half uncle; record the disqualifying presence of a maternal uncle/aunt or multiple paternal uncles.
- [x] Add Article 937 branch-based representation by descendants of uncles/aunts when no original third-class uncles/aunts survive; require a complete family tree for multi-generation calculations.
- [x] Explain Article 938 spouse shares and maternal-side shares from the original estate, with any shortfall borne by paternal-side relatives; add a worked example.
- [x] Add Article 939's method for calculating a khuntha's share where male heirs take twice female heirs; keep it separate from equal maternal-side division.
- [x] Update both inheritance dossiers, structured topics, calculation examples, and calculator safeguards.
- [ ] Compare Articles 936-939 against Official Gazette images and the official consolidated legislation database.
- [ ] Resolve, with authoritative case-law or official interpretive material, the interaction between Article 936's exclusivity wording and a surviving spouse under Article 938; do not extend the exception by assumption.


## Inheritance: Civil Code Articles 940-949 detailed review (2026-12-04)
- [x] Add permanent-marriage requirement and cross-references for spouse shares under Articles 940-941.
- [x] Add collective equal division of the surviving wives' quarter/eighth share under Article 942.
- [x] Distinguish revocable divorce during iddah, bain divorce, divorce during illness, and marriage during illness under Articles 943-945.
- [x] Apply the 1387 amendment to Article 946, the 1389 transitional proviso, repeal of Article 947, and Article 948's remedy after heirs refuse payment.
- [x] Add Article 949's asymmetric sole-spouse outcomes and exact-fraction examples.
- [x] Add non-binding Advisory Opinions 7/1402/14 and 7/1403/1137 on the transitional scope of Article 946 and recovery under Article 948.
- [x] Update both inheritance dossiers, structured topics, calculations and calculator safeguards.
- [ ] Collate Official Gazette images of the 1387 amendment, 1389 proviso and current Articles 940-949; verify official issuer copies of the advisory opinions.
- [ ] Review the temporal application of Article 946 in partially partitioned estates and valuation-date disputes through primary case-law and official opinions.
