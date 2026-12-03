import { readFileSync } from "node:fs";

const path = "docs/legal-content/iran-civil-code-articles.json";
const data = JSON.parse(readFileSync(path, "utf8"));
if (data.format !== "vakeelyar-civil-code-articles") throw new Error("Unexpected Civil Code dataset format");
if (!Array.isArray(data.articles) || data.articles.length !== data.article_count) throw new Error("Civil Code article count mismatch");

const ids = new Set();
const numbers = new Set();
const allowed = new Set(["unverified", "current", "amended", "historical", "repealed"]);
for (const [index, article] of data.articles.entries()) {
  if (!article.id || ids.has(article.id)) throw new Error(`Missing or duplicate article id at row ${index + 1}`);
  ids.add(article.id);
  if (!article.article_number || numbers.has(article.article_number)) throw new Error(`Missing or duplicate article number at row ${index + 1}`);
  numbers.add(article.article_number);
  if (typeof article.text !== "string" || !article.text.trim()) throw new Error(`Empty article text at row ${index + 1}`);
  if (!allowed.has(article.state)) throw new Error(`Invalid legal status at row ${index + 1}`);
  if (/موتور هوش مصنوعی حقوقی حق‌پرور|مشاور هوشمند حقوقی|نظارت وکیل بر پاسخ‌ها/.test(article.text)) {
    throw new Error(`Non-statutory source footer detected in ${article.number}`);
  }
}
console.log(`Validated ${data.articles.length} Civil Code records; source verification remains a separate legal review.`);
