#!/usr/bin/env python3
"""Build-time importer for the three missing criminal-law text collections.

The sources are public legal-text reproductions. Every generated dataset carries
its source, retrieval date, and verification caveat. This script fails closed if
the article headings cannot be parsed or the expected corpus is incomplete.
"""
from __future__ import annotations
import json, re, sys
from datetime import datetime, timezone
from pathlib import Path
import requests
from bs4 import BeautifulSoup
from bs4.element import Tag

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "legal-content"
SOURCES = [
    {
        "key": "islamic-penal-code-1392",
        "name": "قانون مجازات اسلامی مصوب ۱۳۹۲، کتاب‌های اول تا چهارم",
        "url": "https://www.ghazaalmajd.com/laws/islamic-penal-code/",
        "minimum": 650,
        "start_number": 1,
        "max_number": 728,
        "verification": "متن پایه برگرفته از نسخه منتشرشده با ارجاع به مرکز پژوهش‌های مجلس؛ اصلاحات بعدی باید جداگانه با روزنامه رسمی و سامانه ملی قوانین تطبیق داده شوند.",
    },
    {
        "key": "taazirat-book-five-1375",
        "name": "قانون مجازات اسلامی، کتاب پنجم تعزیرات مصوب ۱۳۷۵",
        "url": "https://www.ghazaalmajd.com/laws/islamic-penal-code-book5/",
        "minimum": 180,
        "start_number": 498,
        "max_number": 730,
        "verification": "متن کتاب پنجم با اصلاحات اعلام‌شده در منبع ثانویه؛ برای وضعیت اعتبار هر ماده و نسخ‌های بعدی، تطبیق رسمی لازم است.",
    },
    {
        "key": "criminal-procedure-code-1392",
        "name": "قانون آیین دادرسی کیفری مصوب ۱۳۹۲",
        "url": "https://haghparvar.ir/laws/criminal-procedure",
        "minimum": 500,
        "start_number": 1,
        "max_number": 699,
        "verification": "منبع مدعی نقل از سامانه ملی قوانین و مقررات و به‌روزرسانی ۱۴۰۵/۰۷/۰۶ است؛ پیش از استناد حرفه‌ای با رکورد رسمی و روزنامه رسمی مقابله شود.",
    },
]
DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
HEAD_RE = re.compile(r"^\s*ماده\s*([0-9۰-۹٠-٩]+(?:\s*مکرر)?)", re.I)

def clean(text: str) -> str:
    text = text.replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", re.sub(r"\n{3,}", "\n\n", text)).strip()

def heading_article(tag: Tag):
    label = clean(tag.get_text(" ", strip=True))
    m = HEAD_RE.match(label.translate(DIGITS))
    if not m:
        return None
    return label, m.group(1).replace(" ", "")

def parse_articles(html: str):
    soup = BeautifulSoup(html, "html.parser")
    # Prefer the article-bearing main content to avoid navigation/menu headings.
    main = soup
    headings = []
    for h in main.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        parsed = heading_article(h)
        if parsed:
            headings.append((h, parsed))
    articles = []
    for i, (heading, (label, number)) in enumerate(headings):
        chunks = []
        for node in heading.next_elements:
            if node is heading:
                continue
            if isinstance(node, Tag) and node.name in {"h1","h2","h3","h4","h5","h6"}:
                break
            if isinstance(node, Tag) and node.name in {"p","li","blockquote","td"}:
                value = clean(node.get_text(" ", strip=True))
                if value and (not chunks or chunks[-1] != value):
                    chunks.append(value)
        body = "\n".join(chunks).strip()
        if body:
            articles.append({"article": number, "heading": label, "text": body})
    # Deduplicate repeated anchors/headings while preserving the first substantive body.
    unique = {}
    for item in articles:
        key = item["article"]
        if key not in unique or len(item["text"]) > len(unique[key]["text"]):
            unique[key] = item
    return list(unique.values())

def main():
    session = requests.Session()
    session.headers.update({"User-Agent": "Vakeel-Yar-Legal-Library/1.0 (public legal text indexing)"})
    stamp = datetime.now(timezone.utc).isoformat()
    for spec in SOURCES:
        response = session.get(spec["url"], timeout=45)
        response.raise_for_status()
        response.encoding = "utf-8"
        articles = parse_articles(response.text)
        if spec["key"] == "taazirat-book-five-1375":
            consolidation = {
                "608": {
                    "status": "amended",
                    "status_label": "تبدیل مجازات به جزای نقدی درجه شش",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "به موجب بند «ج» ماده ۱ قانون کاهش مجازات حبس تعزیری، مجازات موضوع ماده ۶۰۸ به جزای نقدی درجه شش تبدیل شده است."
                },
                "612": {
                    "status": "partially_repealed",
                    "status_label": "تبصره منسوخ",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "تبصره ماده درباره مجازات معاونت در قتل عمد، به موجب ماده ۱۵ قانون کاهش مجازات حبس تعزیری و در زمره مصادیق خاص قانونی تعیین مجازات برای معاونت، نسخ شده است؛ صدر ماده باقی است."
                },
                "613": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "حکم خاص شروع به قتل عمد با نسخ مصادیق خاص قانونی تعیین‌کننده مجازات شروع به جرم در ماده ۱۵ قانون کاهش مجازات حبس تعزیری از اعتبار افتاده است؛ ماده ۱۲۲ قانون مجازات اسلامی ملاک عمومی شروع به جرم است."
                },
                "614": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "به موجب بند الف ماده ۱ قانون کاهش مجازات حبس تعزیری، حبس صدر ماده به حبس درجه شش تبدیل شده است؛ تبصره از این تغییر مستثناست."
                },
                "621": {
                    "status": "amended_with_repealed_paragraph",
                    "status_label": "اصلاح‌شده؛ تبصره منسوخ",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "صدر ماده به موجب بند ب ماده ۱ اصلاح شده؛ تبصره سابق به موجب بند پ همان ماده نسخ و شروع به جرم تابع ماده ۱۲۲ قانون مجازات اسلامی است."
                },
                "622": {
                    "status": "amended_by_cross_reference",
                    "status_label": "کاهش مجازات از طریق ماده ۱۰۴ اصلاحی",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۲۲ در فهرست ماده ۱۰۴ اصلاحی قانون مجازات اسلامی قرار گرفت؛ به موجب تبصره الحاقی ماده ۱۰۴، حداقل و حداکثر حبس تعزیری درجه چهار تا هشت برای جرائم قابل گذشت به نصف تقلیل می‌یابد. این اثر، اصلاح مستقیم متن ماده ۶۲۲ در ماده ۱ قانون کاهش نیست."
                },
                "666": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۶۶ و تبصره آن به‌صراحت به موجب ماده ۱۵ قانون کاهش مجازات حبس تعزیری نسخ شده‌اند."
                },
                "677": {
                    "status": "conditionally_amended",
                    "status_label": "اصلاح‌شده مشروط به میزان خسارت",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "به موجب بند «ت» ماده ۱ قانون کاهش مجازات حبس تعزیری، اگر خسارت یکصد میلیون ریال یا کمتر باشد، حبس به جزای نقدی تا دو برابر خسارت تبدیل می‌شود."
                },
                "684": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "به موجب بند «ث» ماده ۱ قانون کاهش مجازات حبس تعزیری، مجازات حبس موضوع ماده به حبس درجه شش تبدیل شده است."
                },
                "655": {
                    "status": "procedural_classification_affected",
                    "status_label": "اثر تبعی اصلاح ماده ۱۰۴ بر شروع به سرقت",
                    "effective_date": "۱۴۰۳/۰۴/۰۸",
                    "note": "ماده ۶۵۵ خود در اصلاح ماده ۱۰۴ نام برده نشده است؛ اما شروع به سرقت‌های مواد ۶۵۶، ۶۵۷، ۶۶۱ و ۶۶۵ که پیش‌تر به حکم عبارت «شروع و معاونت در تمام جرائم مزبور» قابل گذشت بود، پس از حذف آن جرائم از ماده ۱۰۴ دیگر صرفاً بر همان مبنا قابل گذشت نیست. این اثر فقط نسبت به شروع به جرائم یادشده است."
                },
                "656": {
                    "status": "procedural_classification_changed",
                    "status_label": "خروج از فهرست جرائم قابل گذشت ماده ۱۰۴",
                    "effective_date": "۱۴۰۳/۰۴/۰۸",
                    "note": "ماده ۶۵۶ به موجب قانون اصلاح ماده ۱۰۴ مصوب ۱۴۰۳/۰۲/۲۵ از فهرست جرائم قابل گذشت حذف شد. این تغییر، جرم‌انگاری و متن مجازات ماده ۶۵۶ را نسخ نمی‌کند؛ فقط وصف قابل گذشت بودن مبتنی بر ماده ۱۰۴ و آثار شروع و معاونت وابسته به آن را برمی‌دارد."
                },
                "657": {
                    "status": "procedural_classification_changed",
                    "status_label": "خروج از فهرست جرائم قابل گذشت ماده ۱۰۴",
                    "effective_date": "۱۴۰۳/۰۴/۰۸",
                    "note": "ماده ۶۵۷ به موجب قانون اصلاح ماده ۱۰۴ مصوب ۱۴۰۳/۰۲/۲۵ از فهرست جرائم قابل گذشت حذف شد. متن جرم و مجازات ماده نسخ نشده؛ وصف قابل گذشت بودن مبتنی بر ماده ۱۰۴ تغییر کرده است."
                },
                "661": {
                    "status": "procedural_classification_changed",
                    "status_label": "خروج از فهرست جرائم قابل گذشت ماده ۱۰۴",
                    "effective_date": "۱۴۰۳/۰۴/۰۸",
                    "note": "ماده ۶۶۱ به موجب قانون اصلاح ماده ۱۰۴ مصوب ۱۴۰۳/۰۲/۲۵ از فهرست جرائم قابل گذشت حذف شد. متن جرم و مجازات ماده نسخ نشده؛ وصف قابل گذشت بودن مبتنی بر ماده ۱۰۴ تغییر کرده است."
                },
                "665": {
                    "status": "procedural_classification_changed",
                    "status_label": "خروج از فهرست جرائم قابل گذشت ماده ۱۰۴",
                    "effective_date": "۱۴۰۳/۰۴/۰۸",
                    "note": "ماده ۶۶۵ به موجب قانون اصلاح ماده ۱۰۴ مصوب ۱۴۰۳/۰۲/۲۵ از فهرست جرائم قابل گذشت حذف شد. متن جرم و مجازات ماده نسخ نشده؛ وصف قابل گذشت بودن مبتنی بر ماده ۱۰۴ تغییر کرده است."
                },
                "697": {
                    "status": "amended",
                    "status_label": "تبدیل مجازات به جزای نقدی درجه شش",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "به موجب بند «ج» ماده ۱ قانون کاهش مجازات حبس تعزیری، مجازات موضوع ماده ۶۹۷ به جزای نقدی درجه شش تبدیل شده است."
                }
            }
            for item in articles:
                item_number = item["article"].translate(DIGITS)
                if item_number in consolidation:
                    item["consolidation"] = consolidation[item_number]
        if len(articles) < spec["minimum"]:
            raise RuntimeError(f'{spec["key"]}: parsed only {len(articles)} articles; expected at least {spec["minimum"]}.')
        nums = [int(re.match(r"\d+", a["article"].translate(DIGITS)).group()) for a in articles]
        if max(nums) < spec["max_number"]:
            raise RuntimeError(f'{spec["key"]}: highest article number {max(nums)} is below expected final article {spec["max_number"]}.')
        present = sorted(set(nums))
        expected = set(range(spec["start_number"], spec["max_number"] + 1))
        missing_numbers = sorted(expected - set(present))
        empty_text = [a["article"] for a in articles if not a["text"].strip()]
        if empty_text:
            raise RuntimeError(f'{spec["key"]}: empty article bodies: {", ".join(empty_text[:20])}')
        payload = {
            "format": "vakeelyar-criminal-law-articles",
            "version": 1,
            "title": spec["name"],
            "source_url": spec["url"],
            "retrieved_at": stamp,
            "article_count": len(articles),
            "coverage": {
                "start_number": spec["start_number"],
                "expected_final_number": spec["max_number"],
                "present_base_numbers": len(present),
                "missing_base_numbers": missing_numbers,
                "note": "فهرست شماره‌های پایهٔ غایب برای ممیزی است؛ غیبت شماره به‌تنهایی به معنی نسخ یا عدم اعتبار ماده نیست. مواد مکرر جداگانه نگهداری می‌شوند."
            },
            "verification": spec["verification"],
            "status": "source_text_imported_official_reconciliation_required",
            "articles": articles,
        }
        target = OUT / f'{spec["key"]}-articles.json'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f'{target.relative_to(ROOT)}: {len(articles)} articles')
if __name__ == "__main__":
    main()
