#!/usr/bin/env python3
"""Import the consolidated Iranian Civil Code text for editorial review.\n\nA generated dataset is committed as an unverified working transcription.

The mirror states that its consolidated text is based on qavanin.ir. Imported
records remain UNVERIFIED until a human compares them with primary publications.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

SOURCE_URL = "https://haghparvar.ir/laws/civil-code"
OFFICIAL_URL = "https://qavanin.ir/Law/TreeText/?IDS=12021850837713548188"
OUTPUT = Path("docs/legal-content/iran-civil-code-articles.json")
PERSIAN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
ARTICLE_RE = re.compile(r"^ماده\s*([0-9۰-۹٠-٩]+(?:\s*مکرر)?)")

def normalize_digits(value: str) -> str:
    return value.translate(PERSIAN_DIGITS).strip()

def main() -> int:
    req = Request(SOURCE_URL, headers={"User-Agent": "VakeelYar-Legal-Text-Importer/1.0"})
    with urlopen(req, timeout=60) as response:
        html = response.read()
        encoding = response.headers.get_content_charset() or "utf-8"
    soup = BeautifulSoup(html.decode(encoding, errors="replace"), "html.parser")

    found = []
    headings = soup.find_all(["h2", "h3", "h4"])
    for heading in headings:
        heading_text = " ".join(heading.get_text(" ", strip=True).split())
        match = ARTICLE_RE.match(heading_text)
        if not match:
            continue
        body_parts = []
        for node in heading.find_all_next(["h2", "h3", "h4", "p", "li"]):
            if node.name in ("h2", "h3", "h4"):
                break
            value = " ".join(node.get_text(" ", strip=True).split())
            if value:
                body_parts.append(value)
        body = "\n".join(dict.fromkeys(body_parts)).strip()
        if not body:
            continue
        number = normalize_digits(match.group(1))
        status = "unverified"
        lowered = body
        if "نسخ" in lowered or "حذف" in lowered or "منسوخ" in lowered:
            status = "unverified"  # requires legal/editorial review; do not infer repeal
        found.append({
            "id": "cc-" + re.sub(r"[^0-9a-zA-Z-]", "-", number),
            "number": "ماده " + number,
            "article_number": number,
            "book": "",
            "text": body,
            "verbatim_text": body,
            "version": "متن تجمیعی منبع ثانویه؛ نیازمند تطبیق رسمی",
            "state": status,
            "source": SOURCE_URL,
            "source_title": "متن تنقیح‌شده قانون مدنی در حق‌پرور",
            "official_source_url": OFFICIAL_URL,
            "source_basis": "secondary_mirror_claiming_qavanin_basis",
            "note": "واردشده خودکار؛ تا تطبیق لفظ‌به‌لفظ با منبع رسمی، برای استناد نهایی تأییدنشده است.",
        })

    # Duplicate article numbers can occur in mirrors; retain each distinct text,
    # but fail if the page structure did not yield a plausible full statute.
    unique = {}
    for item in found:
        key = (item["article_number"], item["text"])
        unique[key] = item
    articles = list(unique.values())
    if len(articles) < 1000:
        print(f"Refusing partial import: only {len(articles)} article-like records found.", file=sys.stderr)
        return 2

    payload = {
        "format": "vakeelyar-civil-code-articles",
        "schema_version": 1,
        "law_id": "iran-civil-code",
        "title_fa": "قانون مدنی ایران با اصلاحات و الحاقات منعکس‌شده در منبع",
        "imported_at": datetime.now(timezone.utc).isoformat(),
        "source_last_updated_label": "۱۴۰۵/۰۷/۰۳ (برچسب اعلامی صفحه منبع؛ مستقل از تاریخ امروز و نیازمند بررسی)",
        "source_url": SOURCE_URL,
        "primary_source_url": OFFICIAL_URL,
        "source_verification": "pending_primary_source_review",
        "article_count": len(articles),
        "articles": articles,
        "editorial_warning": "این خروجی نسخه کاری استخراج‌شده از یک بازنشرگر است؛ وضعیت اعتبار هر ماده تأیید نشده و پیش از استناد باید با متن رسمی و قوانین اصلاحی تطبیق شود."
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Imported {len(articles)} distinct article records into {OUTPUT}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
