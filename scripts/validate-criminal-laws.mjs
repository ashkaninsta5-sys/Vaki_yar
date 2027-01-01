#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const specs = [
  ["islamic-penal-code-1392", 728, "1", "728"],
  ["taazirat-book-five-1375", 217, "498", "730"],
  ["computer-crimes-law-1388", 32, "729", "784"],
  ["electronic-evidence-regulation-1393", 48, "1", "48"],
  ["criminal-procedure-code-1392", 699, "1", "699"],
  ["anti-corruption-fraud-law-1367", 8, "1", "8"],
  ["transfer-of-nonowned-property-law-1308", 9, "1", "9"],
  ["introducing-nonowned-property-law-1308", 3, "1", "3"],
  ["collusion-to-commit-fraud-law-1307", 2, "1", "2"],
  ["anti-narcotics-law-1367", 44, "1", "46"],
  ["arms-and-ammunition-law-1390", 28, "1", "28"],
  ["cheque-issuance-law-1355", 26, "1", "25"],
];
const fail = message => { console.error("CRIMINAL LAW VALIDATION FAILED: " + message); process.exitCode = 1; };
const read = file => fs.readFileSync(path.join(root, file), "utf8");

for (const [key, expectedCount, first, last] of specs) {
  const file = `docs/legal-content/${key}-articles.json`;
  let data;
  try { data = JSON.parse(read(file)); }
  catch (error) { fail(`${file}: ${error.message}`); continue; }
  if (!Array.isArray(data.articles)) { fail(`${key}: articles is not an array`); continue; }
  if (data.article_count !== expectedCount || data.articles.length !== expectedCount)
    fail(`${key}: expected ${expectedCount} articles, metadata=${data.article_count}, actual=${data.articles.length}`);
  if (!data.title || !data.source_url || !data.retrieved_at || !data.verification)
    fail(`${key}: missing source or verification metadata`);
  if (data.status !== "source_text_imported_official_reconciliation_required")
    fail(`${key}: unsafe or missing verification status`);
  const ids = data.articles.map(item => String(item.article));
  if (ids[0] !== first || ids[ids.length - 1] !== last)
    fail(`${key}: expected article range ${first}-${last}, got ${ids[0]}-${ids[ids.length - 1]}`);
  if (new Set(ids).size !== ids.length) fail(`${key}: duplicate article identifiers`);
  for (const item of data.articles) {
    if (!item || !String(item.article ?? "").trim() || !String(item.text ?? "").trim())
      fail(`${key}: empty article identifier or body`);
    if (item?.consolidation?.status === "repealed")
      fail(`${key}: repealed article ${item.article} leaked into the current-law dataset`);
  }
  if (!data.coverage || !Array.isArray(data.coverage.missing_base_numbers))
    fail(`${key}: missing coverage audit data`);
  console.log(`OK ${key}: ${data.articles.length} articles; missing base numbers: ${data.coverage.missing_base_numbers.length}`);
}

const historicalSpecs = [
  ["taazirat-book-five-1375", 233, 498, 730],
  ["computer-crimes-law-1388", 56, 729, 784],
  ["anti-narcotics-law-1367", 47, 1, 46],
];
for (const [key, expectedCount, first, last] of historicalSpecs) {
  const file = `docs/legal-content/${key}-historical-articles.json`;
  let data;
  try { data = JSON.parse(read(file)); }
  catch (error) { fail(`${file}: ${error.message}`); continue; }
  if (data.status !== "historical_source_text_includes_repealed_provisions_not_current_law")
    fail(`${key}: historical archive is not clearly marked as non-current`);
  if (!Array.isArray(data.articles) || data.articles.length !== expectedCount)
    fail(`${key}: expected ${expectedCount} historical articles`);
  const ids = (data.articles || []).map(item => Number(String(item.article).replace(/[^0-9]/g, "")));
  for (let n = first; n <= last; n++) {
    if (!ids.includes(n)) fail(`${key}: historical archive missing article ${n}`);
  }
  if ((data.articles || []).some(item => !String(item.text || "").trim()))
    fail(`${key}: historical archive contains an empty article body`);
  const repealed = (data.articles || []).filter(item => item?.consolidation?.status === "repealed").length;
  if (!repealed) fail(`${key}: historical archive contains no explicitly marked repealed provisions`);
  console.log(`OK ${key} historical archive: ${data.articles.length} articles; ${repealed} marked repealed`);
}

// Legal-status regression checks for provisions whose historical text must not leak into current law.
const taaziratCurrent = JSON.parse(read("docs/legal-content/taazirat-book-five-1375-articles.json"));
const taaziratHistory = JSON.parse(read("docs/legal-content/taazirat-book-five-1375-historical-articles.json"));
const taaziratCurrentIds = new Set(taaziratCurrent.articles.map(item => String(item.article)));
const taaziratHistoryById = new Map(taaziratHistory.articles.map(item => [String(item.article), item]));
const requiredTaaziratRepeals = ["613", "625", "626", "627", "628", "629", "642", "645", "646", "655", "660", "666", "686", "726", "727", "728"];
for (const id of requiredTaaziratRepeals) {
  if (taaziratCurrentIds.has(id)) fail(`Taazirat Article ${id} is repealed but appears in current-law dataset`);
  if (taaziratHistoryById.get(id)?.consolidation?.status !== "repealed")
    fail(`Taazirat Article ${id} is not explicitly marked repealed in historical archive`);
}
for (const id of ["614", "684"]) {
  const note = taaziratCurrent.articles.find(item => String(item.article) === id)?.consolidation?.note || "";
  if (!note.includes("تبصره از این تغییر مستثناست"))
    fail(`Taazirat Article ${id}: exception for its note is missing`);
}

const narcoticsCurrent = JSON.parse(read("docs/legal-content/anti-narcotics-law-1367-articles.json"));
const narcoticsIds = new Set(narcoticsCurrent.articles.map(item => String(item.article)));
for (const id of ["10", "32", "32مکرر"]) {
  if (narcoticsIds.has(id)) fail(`Anti-narcotics Article ${id} is repealed but appears in current-law dataset`);
}
for (let id = 1; id <= 46; id++) {
  if (![10, 32].includes(id) && !narcoticsIds.has(String(id)))
    fail(`Anti-narcotics current-law dataset is missing Article ${id}`);
}

const cyberCurrent = JSON.parse(read("docs/legal-content/computer-crimes-law-1388-articles.json"));
const cyberHistory = JSON.parse(read("docs/legal-content/computer-crimes-law-1388-historical-articles.json"));
const cyberCurrentIds = new Set(cyberCurrent.articles.map(item => Number(String(item.article))));
const cyberHistoryById = new Map(cyberHistory.articles.map(item => [Number(String(item.article)), item]));
for (let id = 756; id <= 779; id++) {
  if (cyberCurrentIds.has(id)) fail(`Computer Crimes Article ${id} is repealed but appears in current-law dataset`);
  if (cyberHistoryById.get(id)?.consolidation?.status !== "repealed")
    fail(`Computer Crimes Article ${id} is not explicitly marked repealed in historical archive`);
}


const cheque = JSON.parse(read("docs/legal-content/cheque-issuance-law-1355-articles.json"));
const chequeById = new Map(cheque.articles.map(item => [String(item.article).replace(/\\s/g, ""), item]));
for (const id of ["1", "4", "5", "6", "7", "21", "21مکرر", "23", "24", "25"]) {
  if (!chequeById.has(id)) fail(`Cheque Law dataset is missing Article ${id}`);
  if (!chequeById.get(id).consolidation) fail(`Cheque Law Article ${id} is missing amendment metadata`);
}
if (!read("criminal-laws.html").includes('value="cheque-issuance-law-1355"')) fail("criminal-laws.html has no cheque law selector option");
if (!read("criminal-laws.js").includes('key:"cheque-issuance-law-1355"')) fail("criminal-laws.js does not load the cheque law");
if (!read("app.js").includes('key:"cheque-issuance-law-1355"')) fail("unified repository search does not index the cheque law");

// Python dictionaries silently overwrite duplicate keys; reject that risk in legal annotations.
const importer = read("scripts/import-criminal-laws.py");
const mapStart = importer.indexOf("            consolidation = {");
const mapEnd = importer.indexOf("            for item in articles:", mapStart);
if (mapStart < 0 || mapEnd < 0) fail("Could not locate Taazirat consolidation map for duplicate-key audit");
else {
  const mapText = importer.slice(mapStart, mapEnd);
  const keys = [...mapText.matchAll(/^                "([^"]+)": {/gm)].map(match => match[1]);
  const seen = new Set();
  for (const key of keys) {
    if (seen.has(key)) fail(`Duplicate Taazirat consolidation key: ${key}`);
    seen.add(key);
  }
}

for (const key of ["taazirat-book-five-1375", "computer-crimes-law-1388", "anti-narcotics-law-1367"]) {
  const archiveKey = `historical:${key}`;
  if (!read("criminal-laws.html").includes(`value="${archiveKey}"`))
    fail(`criminal-laws.html has no separate historical archive option for ${key}`);
  if (!read("criminal-laws.js").includes(`key:"${archiveKey}"`))
    fail(`criminal-laws.js does not load historical archive for ${key}`);
}
if (!read("criminal-laws.js").includes("آرشیو تاریخی، نه قانون جاری"))
  fail("historical archive warning is missing from the article display");

const page = read("criminal-laws.html");
const pageScript = read("criminal-laws.js");
const app = read("app.js");
for (const [key] of specs) {
  if (!page.includes(`value="${key}"`)) fail(`criminal-laws.html has no selector option for ${key}`);
  if (!pageScript.includes(`key:"${key}"`)) fail(`criminal-laws.js does not load ${key}`);
  if (!app.includes(`key:"${key}"`)) fail(`unified repository search does not index ${key}`);
}
if (process.exitCode) process.exit(process.exitCode);
console.log("All criminal-law datasets and all three UI/search entry points passed validation.");
