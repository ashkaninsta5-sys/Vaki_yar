#!/usr/bin/env python3
"""Build-time importer for the three missing criminal-law text collections.

The sources are public legal-text reproductions. Every generated dataset carries
its source, retrieval date, and verification caveat. This script fails closed if
the article headings cannot be parsed or the expected corpus is incomplete.
"""
from __future__ import annotations
import json, re, sys, time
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
        "key": "computer-crimes-law-1388",
        "name": "قانون جرایم رایانه‌ای مصوب ۱۳۸۸، مواد ۷۲۹ تا ۷۸۴",
        "url": "https://lawlex.ir/laws/jarayem-rayaneei",
        "minimum": 31,
        "start_number": 729,
        "max_number": 784,
        "verification": "متن قانون جرایم رایانه‌ای با شماره‌گذاری مواد الحاقی کتاب پنجم؛ مواد ۷۵۶ تا ۷۷۹ به موجب ماده ۶۹۸ قانون آیین دادرسی کیفری نسخ شده‌اند. مبالغ جزای نقدی با تصویب‌نامه تعدیل ۱۴۰۳ مقابله شده‌اند؛ تطبیق نهایی با روزنامه رسمی و سامانه ملی قوانین لازم است.",
    },
    {
        "key": "electronic-evidence-regulation-1393",
        "name": "آیین‌نامه جمع‌آوری و استنادپذیری ادله الکترونیکی مصوب ۱۳۹۳/۰۵/۱۲",
        "url": "https://www.tasnimnews.ir/fa/news/1393/05/14/452040/آیین-نامه-جمع-آوری-و-استنادپذیری-ادله-الکترونیکی-تصویب-شد",
        "minimum": 48,
        "start_number": 1,
        "max_number": 48,
        "verification": "متن ۴۸ ماده و ۱۱ تبصره از گزارش تسنیم مورخ ۱۳۹۳/۰۵/۱۴ به نقل از اداره کل روابط عمومی قوه قضائیه؛ گزارش، تصویب آیین‌نامه در ۱۳۹۳/۰۵/۱۲ را تأیید می‌کند. منبع بازنشر خبری است و برای استناد حرفه‌ای باید با نسخه ابلاغی/رسمی مقابله شود.",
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
    {
        "key": "anti-corruption-fraud-law-1367",
        "name": "قانون تشدید مجازات مرتکبین ارتشاء، اختلاس و کلاهبرداری مصوب ۱۳۶۷",
        "url": "https://lawlex.ir/laws/tashdid",
        "minimum": 8,
        "start_number": 1,
        "max_number": 8,
        "verification": "متن کامل ۸ ماده و تبصره‌ها از بازنشر قانون با ارجاع به متن مرکز پژوهش‌های مجلس وارد می‌شود؛ اصلاح ماده ۳ در ۱۴۰۳/۰۳/۳۰ و نسخ/تغییر تبصره‌ها باید جداگانه با روزنامه رسمی و سامانه ملی قوانین مقابله شود. این داده گواهی تنقیح رسمی نیست.",
    },
    {
        "key": "transfer-of-nonowned-property-law-1308",
        "name": "قانون مجازات راجع به انتقال مال غیر مصوب ۱۳۰۸",
        "url": "https://law-ir.ir/law/cat/308/",
        "minimum": 9,
        "start_number": 1,
        "max_number": 9,
        "verification": "متن ۹ ماده از مجموعه قوانین Law-ir وارد می‌شود؛ به علت قدمت قانون و ارجاع تاریخی ماده ۱ به ماده ۲۳۸ قانون مجازات عمومی، اثر قوانین لاحق به‌ویژه قانون تشدید و اصلاحات ماده ۱۰۴ باید جداگانه سنجیده شود. متن رسمی مقابله نهایی لازم است.",
    },
    {
        "key": "arms-and-ammunition-law-1390",
        "name": "قانون مجازات قاچاق اسلحه و مهمات و دارندگان سلاح و مهمات غیرمجاز مصوب ۱۳۹۰ با اصلاحات ۱۴۰۳",
        "url": "https://law-ir.ir/law/cat/1719/",
        "minimum": 28,
        "start_number": 1,
        "max_number": 28,
        "verification": "متن پایه ۱۳۹۰ از بازنشر Law-ir و اصلاحیه مصوب ۱۴۰۳/۱۲/۲۲ تأییدشده در ۱۴۰۴/۰۱/۲۰ از بازنشر متن اصلاحی وارد می‌شود. مواد ۲، ۵، ۶، ۷ و ۸ اصلاح و مواد ۱۹ تا ۲۵ الحاق شده‌اند؛ مواد پیشین ۱۹ تا ۲۱ به ۲۶ تا ۲۸ تغییر شماره یافته‌اند. متن و تاریخ اثر باید با روزنامه رسمی مقابله نهایی شود.",
    },
    {
        "key": "cheque-issuance-law-1355",
        "name": "قانون صدور چک مصوب ۱۳۵۵/۰۴/۱۶ با اصلاحات و الحاقات بعدی تا متن تجمیعی در دسترس",
        "url": "https://haghparvar.ir/laws/cheque",
        "minimum": 26,
        "start_number": 1,
        "max_number": 25,
        "verification": "متن تجمیعی بازنشرشده با ارجاع به سامانه ملی قوانین و مقررات؛ نسخه در دسترس در ۱۴۰۵/۰۷/۰۶ به‌روزرسانی شده است. اصلاحات ۱۳۷۲، ۱۳۷۶، ۱۳۸۲، ۱۳۹۷، ۱۴۰۰ و تعدیل جزای نقدی ماده ۷ در ۱۴۰۳ در متن/فراداده منعکس شده‌اند. پیوند منبع رسمی qavanin.ir در صفحه منبع موجود است، اما دریافت مستقیم آن در این مرحله ممکن نشد؛ بنابراین وضعیت «نیازمند مقابله رسمی» حفظ می‌شود."
    },
    {
        "key": "anti-narcotics-law-1367",
        "name": "قانون مبارزه با مواد مخدر مصوب ۱۳۶۷/۰۸/۰۳ با اصلاحات و الحاقات بعدی",
        "url": "https://lawlex.ir/laws/mavad-mokhader",
        "minimum": 43,
        "start_number": 1,
        "max_number": 46,
        "verification": "متن تجمیعی ۴۷ عنوان ماده (مواد ۱ تا ۴۶ و ماده ۳۲ مکرر) از بازنشر Lawlex که منبع رسمی پایه را مرکز پژوهش‌های مجلس معرفی می‌کند. ماده ۱۰، ماده ۳۲ و ماده ۳۲ مکرر در منبع با وضعیت منسوخ/حذف‌شده مشخص شده‌اند. این سه عنوان در آرشیو تاریخی نگهداری و از مجموعه جاری حذف می‌شوند. اصلاحات و مبالغ جزای نقدی و اثر قوانین لاحق باید با متن رسمی و روزنامه رسمی مقابله شود؛ این داده گواهی تنقیح رسمی نیست.",
    },
    {
        "key": "collusion-to-commit-fraud-law-1307",
        "name": "قانون مجازات اشخاصی که برای بردن مال غیر تبانی می‌نمایند مصوب ۱۳۰۷",
        "url": "https://lawlex.ir/laws/mjazat-ashkhasi-brdn-mal-ghir-tbani-mi-nmaind",
        "minimum": 2,
        "start_number": 1,
        "max_number": 2,
        "verification": "متن دو ماده و تبصره از بازنشر Lawlex با معرفی متن رسمی مرکز پژوهش‌های مجلس مقابله شده است؛ نسخه رسمی روزنامه/تصویر مصوبه و وضعیت تنقیحی و کیفر جاری باید جداگانه بررسی شود. ارجاع ماده ۱ به ماده ۲۳۸ قانون مجازات عمومی تاریخی است و مجازات جاری را به‌تنهایی تعیین نمی‌کند.",
    },
    {
        "key": "introducing-nonowned-property-law-1308",
        "name": "قانون مجازات اشخاصی که مال غیر را به عوض مال خود معرفی می‌نمایند مصوب ۱۳۰۸",
        "url": "https://law-ir.ir/law/cat/307/",
        "minimum": 3,
        "start_number": 1,
        "max_number": 3,
        "verification": "متن ۳ ماده از مجموعه قوانین Law-ir وارد می‌شود؛ ماده ۲ به قسمت اخیر ماده ۲۳۸ قانون مجازات عمومی ارجاع تاریخی دارد و تطبیق مجازات جاری باید با قوانین لاحق انجام شود. متن رسمی مقابله نهایی لازم است.",
    },
]
DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
ORDINAL_ARTICLES = {"اول": "1", "دوم": "2", "سوم": "3"}
def normalize_article_number(value: str) -> str:
    value = value.translate(DIGITS).replace(" ", "")
    return ORDINAL_ARTICLES.get(value, value)

HEAD_RE = re.compile(r"^\s*ماده\s*([0-9۰-۹٠-٩]+|اول|دوم|سوم)(?:\s*(مکرر))?", re.I)

def clean(text: str) -> str:
    # Strip invisible direction/format controls that some legal-text pages insert around Persian headings.
    text = re.sub(r"[\u200b-\u200f\u202a-\u202e\ufeff]", "", text)
    text = text.replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", re.sub(r"\n{3,}", "\n\n", text)).strip()
def heading_article(tag: Tag):
    label = clean(tag.get_text(" ", strip=True))
    m = HEAD_RE.match(label.translate(DIGITS))
    if not m:
        return None
    return label, normalize_article_number(m.group(1) + (" مکرر" if m.group(2) else ""))

def parse_articles(html: str):
    soup = BeautifulSoup(html, "html.parser")
    heading_articles = []
    for heading in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        parsed = heading_article(heading)
        if not parsed:
            continue
        label, number = parsed
        chunks = []
        for node in heading.next_elements:
            if node is heading:
                continue
            if isinstance(node, Tag) and node.name in {"h1", "h2", "h3", "h4", "h5", "h6"}:
                break
            if isinstance(node, Tag) and node.name in {"p", "li", "blockquote", "td"}:
                value = clean(node.get_text(" ", strip=True))
                if value and (not chunks or chunks[-1] != value):
                    chunks.append(value)
        body = "\n".join(chunks).strip()
        if body:
            heading_articles.append({"article": number, "heading": label, "text": body})

    lines = [clean(line) for line in soup.get_text("\n").splitlines()]
    line_articles = []
    current_label = None
    current_number = None
    current_chunks = []
    article_line = re.compile(
        r"^ماده\s*([0-9۰-۹٠-٩]+|اول|دوم|سوم)(?:\s*(مکرر))?\s*(?:[ـ\-–—:：]\s*)?(.*)$"
    )
    for line in lines:
        if not line:
            continue
        match = article_line.match(line.translate(DIGITS))
        if match:
            if current_number and current_chunks:
                line_articles.append({
                    "article": current_number,
                    "heading": current_label,
                    "text": "\n".join(current_chunks).strip()
                })
            current_number = normalize_article_number(match.group(1) + (" مکرر" if match.group(2) else ""))
            current_label = line
            current_chunks = [match.group(3).strip()] if match.group(3).strip() else []
        elif current_number:
            current_chunks.append(line)
    if current_number and current_chunks:
        line_articles.append({
            "article": current_number,
            "heading": current_label,
            "text": "\n".join(current_chunks).strip()
        })

    unique = {}
    for item in heading_articles + line_articles:
        key = item["article"]
        if key not in unique or len(item["text"]) > len(unique[key]["text"]):
            unique[key] = item
    return list(unique.values())

def get_with_retry(session: requests.Session, url: str, timeout: int = 45):
    """Fetch a public source politely, retrying transient rate limits and server errors."""
    last_error = None
    for attempt in range(7):
        try:
            response = session.get(url, timeout=timeout)
            if response.status_code == 429 or 500 <= response.status_code < 600:
                retry_after = response.headers.get("Retry-After")
                try:
                    delay = min(60, max(2, int(retry_after))) if retry_after else min(60, 2 ** attempt * 2)
                except ValueError:
                    delay = min(60, 2 ** attempt * 2)
                if attempt == 6:
                    response.raise_for_status()
                print(f"Temporary HTTP {response.status_code} for {url}; retrying in {delay}s (attempt {attempt + 1}/7).", flush=True)
                time.sleep(delay)
                continue
            response.raise_for_status()
            return response
        except requests.RequestException as exc:
            last_error = exc
            if attempt == 6:
                raise
            delay = min(60, 2 ** attempt * 2)
            print(f"Temporary request error for {url}: {exc}; retrying in {delay}s (attempt {attempt + 1}/7).", flush=True)
            time.sleep(delay)
    if last_error:
        raise last_error
    raise RuntimeError(f"Unable to fetch {url}")

def main():
    session = requests.Session()
    session.headers.update({"User-Agent": "Vakeel-Yar-Legal-Library/1.0 (public legal text indexing)", "Accept": "text/html,application/xhtml+xml"})
    stamp = datetime.now(timezone.utc).isoformat()
    for spec in SOURCES:
        response = get_with_retry(session, spec["url"], timeout=45)
        response.encoding = "utf-8"
        articles = parse_articles(response.text)
        if spec["key"] == "introducing-nonowned-property-law-1308" and not articles:
            # The source page may render article text outside parseable headings.
            # Preserve the complete three-article text as transcribed on the cited source page.
            articles = [
                {
                    "article": "1",
                    "heading": "ماده 1",
                    "text": "هرگاه محکوم علیه یا مدیون یا کفیل مال غیر را مال خود معرفی نماید و همچنین اگر مدعی علیه برای تأمین مدعی به مال متعلق به غیر را مال خود معرفی کند و برای وصول حق محکوم له یا داین و یا تأمین مدعی به عملیاتی نسبت به آن مال شود محکوم له یا دائن و یا طرفی که مدعی به او تأمین شده مسئول خسارت وارده بر صاحب مال نخواهد بود و صاحب مال می تواند برای جبران خسارت خود به کسی که مال او را مال خود معرفی کرده است مراجعه کند.\\nتبصره- اشخاصی که از ابتدای 1303 تا تاریخ اجرای این قانون در موارد مذکوره در ماده فوق مال غیر را مال خود معرفی کرده‌اند نیز مشمول مادة فوق خواهند بود."
                },
                {
                    "article": "2",
                    "heading": "ماده 2",
                    "text": "محکوم علیه یا مدیون یا ضامن یا کفیلی که بدون مجوز قانونی و با علم به اینکه مال متعلق به او نیست مال خود معرفی کرده و عملیاتی که نسبت به آن مال شده باشد مطابق قسمت اخیر ماده 238 قانون مجازات عمومی مجازات خواهد شد."
                },
                {
                    "article": "3",
                    "heading": "ماده 3",
                    "text": "این قانون در 15 خرداد 1308 به موقع اجراء گذارده می‌شود."
                }
            ]
        if spec["key"] == "collusion-to-commit-fraud-law-1307":
            # The two provisions are reproduced verbatim from the cited legal-text source.
            # Keep the historical text distinct from any later penalty/consolidation analysis.
            articles = [
                {
                    "article": "1",
                    "heading": "ماده ۱",
                    "text": "هر گاه اشخاصی با یکدیگر تبانی کرده و برای بردن مالی که متعلق به غیر است بر همدیگر اقامه دعوی نمایند این اقدام آنها جزء تشبث به وسایل متقلبانه برای بردن مال دیگری که به موجب ماده ۲۳۸ قانون مجازات عمومی پیش‌بینی شده است محسوب و به مجازات مندرجه در ماده مزبوره محکوم خواهند شد."
                },
                {
                    "article": "2",
                    "heading": "ماده ۲",
                    "text": "اشخاصی که به عنوان شخص ثالث در دعوایی وارد شده یا به عنوان شخص ثالث بر حکمی اعتراض کرده یا بر محکوم‌به حکمی مستقیماً اقامه دعوی نمایند و این اقدامات آنها ناشی از تبانی با یکی از اصحاب دعوی برای بردن مال یا تضییع حق طرف دیگر دعوی باشد کلاهبردار محسوب و علاوه بر تأدیه خسارات وارده به مجازات کلاهبرداری محکوم خواهند بود. تبانی هر یک از طرفین دعوای اصلی با اشخاص فوق نیز در حکم کلاهبرداری است و مرتکب به مجازات مذکوره محکوم می‌گردد. تبصره ـ اشخاصی که اقدامات مذکوره در فوق را قبل از تاریخ اجرای این قانون نموده‌اند در صورتی مجازات خواهند شد که پس از تاریخ اجرای این قانون نیز آن اقدامات را تعقیب نمایند."
                }
            ]

        if spec["key"] == "electronic-evidence-regulation-1393":
            # Keep only the 48 numbered provisions of the regulation; exclude navigation and incidental references.
            articles = [
                item for item in articles
                if item["article"].translate(DIGITS).isdigit()
                and 1 <= int(item["article"].translate(DIGITS)) <= 48
            ]
        if spec["key"] == "arms-and-ammunition-law-1390":
            # Some public mirrors intermittently return a partial HTML response with HTTP 200.
            # Retry parsing before failing closed; never substitute guessed or partial base text.
            required = {str(n) for n in range(1, 22)}
            by_number = {item["article"].translate(DIGITS).strip(): dict(item) for item in articles}
            for retry in range(3):
                if required.issubset(by_number):
                    break
                print(
                    "arms-and-ammunition-law-1390: incomplete source response; "
                    f"parsed={sorted(by_number)}; refetching ({retry + 1}/3)",
                    flush=True,
                )
                time.sleep(2 ** retry)
                retry_response = get_with_retry(session, spec["url"], timeout=45)
                retry_response.encoding = "utf-8"
                retry_articles = parse_articles(retry_response.text)
                by_number = {item["article"].translate(DIGITS).strip(): dict(item) for item in retry_articles}
            if not required.issubset(by_number):
                missing = sorted(required - set(by_number), key=int)
                raise RuntimeError(
                    "arms-and-ammunition-law-1390: base text missing article numbers "
                    + ", ".join(missing)
                )
            articles = [by_number[str(n)] for n in range(1, 19)]
            articles.extend([
                {"article":"19","heading":"ماده ۱۹ (الحاقی ۱۴۰۳/۱۲/۲۲)","text":"وسیله نقلیه حامل سلاح غیرمجاز بیش از یک قبضه انواع سلاح گرم جنگی یا قطعات مؤثر از چند قبضه یا بیش از صد تیر انواع مهمات آن یا بیش از یک قبضه نارنجک جنگی و موشک آر.پی.جی یا بیش از یک قبضه انواع سلاح شکاری یا بیش از چهارصد فشنگ آن یا هر میزان مواد میکروبی یا رادیواکتیو یا منفجره نظامی، بیش از دویست کیلوگرم مواد ناریه یا مواد منفجره غیرنظامی یا گازهای بیهوش‌کننده، بیش از صد کیلوگرم گازهای بی‌حس‌کننده، بیش از چهارصد کیلوگرم مواد محترقه، بیش از پانصد کیلوگرم گازهای اشک‌آور، بیش از یک‌هزار کیلوگرم مواد شیمیایی موضوع این قانون یا بیش از صد دستگاه شوک‌دهنده‌ها به نفع دولت ضبط می‌شود."},
                {"article":"20","heading":"ماده ۲۰ (الحاقی ۱۴۰۳/۱۲/۲۲)","text":"هر شخصی که مکان یا هر نوع فضایی را برای خرید و فروش، ساخت، متصل کردن قطعات (مونتاژ)، تعمیر غیرمجاز سلاح دایر یا اداره کند، به حبس درجه چهار محکوم می‌شود و چنانچه برای انجام جرائم مذکور یا از طریق ارتکاب آنها وجه، مال، منفعت، خدمت یا امتیاز مالی کسب کرده باشد، علاوه بر حبس درجه چهار، به ضبط عواید حاصل از جرم و جزای نقدی معادل دو تا پنج برابر عواید حاصل از جرم نیز محکوم می‌شود.\nتبصره ـ چنانچه جرائم موضوع این ماده تحت پوشش امور خیریه یا خدماتی یا فروش کالا و امثال آن صورت پذیرد، مرتکب به حداکثر مجازات‌های مقرر در این ماده محکوم می‌شود."},
                {"article":"21","heading":"ماده ۲۱ (الحاقی ۱۴۰۳/۱۲/۲۲)","text":"کلیه عواید حاصل از موضوع ماده (۱۹) این قانون و قاچاق و خرید و فروش اسلحه و مهمات موضوع این قانون و نیز اموال مورد استفاده در ارتکاب جرائم مذکور، به نفع دولت ضبط می‌شود. بیست درصد (۲۰٪) ارزش ریالی عواید موضوع این ماده در قالب بودجه سنواتی علاوه بر بودجه جاری دستگاه به سازمان کاشف اختصاص می‌یابد تا برای نیروهای عمل‌کننده در اجرای این قانون هزینه نماید."},
                {"article":"22","heading":"ماده ۲۲ (الحاقی ۱۴۰۳/۱۲/۲۲)","text":"محل نگهداری اسلحه و مهمات قاچاق موضوع این قانون در صورتی متعلق به مرتکب بوده یا توسط مالک محل برای نگهداری کالای قاچاق موضوع این قانون در اختیار مرتکب قرار گرفته باشد، با رعایت نصاب‌ها و تبصره‌های این ماده به نفع دولت ضبط می‌شود.\n۱ـ بیش از یک قبضه سلاح گرم سنگین و نیمه‌سنگین (از قبیل انواع موشک‌انداز، آر.پی.جی)، بیش از پنج قبضه سلاح گرم سبک خودکار، بیش از ده قبضه نارنجک جنگی و سلاح گرم سبک غیرخودکار، بیش از پانزده قبضه سلاح شکاری؛\n۲ـ بیش از ده قبضه موشک آر.پی.جی، بیش از بیست تیر سلاح‌های گرم نیمه‌سنگین و سنگین، بیش از صد تیر سلاح گرم سبک خودکار، بیش از پانصد تیر سلاح گرم سبک غیرخودکار، بیش از هزار تیر سلاح شکاری؛\n۳ـ هر میزان مواد میکروبی یا رادیواکتیو یا منفجره نظامی، بیش از پانصد کیلوگرم گازهای بیهوش‌کننده، بیش از هزار کیلوگرم مواد ناریه یا مواد منفجره غیرنظامی یا گازهای بی‌حس‌کننده، بیش از دو هزار کیلوگرم مواد محترقه، بیش از سه هزار کیلوگرم گازهای اشک‌آور، بیش از سه هزار کیلوگرم مواد شیمیایی موضوع این قانون یا بیش از پانصد دستگاه شوک‌دهنده.\nتبصره ۱ـ مقصود از محل نگهداری در این ماده، مال غیرمنقولی است که سلاح و مهمات در آن یا توابع متصل به آن از قبیل انباری، چاه یا مشاعات نگهداری شده یا مکان یا فضای نگهداری کالای قاچاق موضوع این ماده (مانند گاوصندوق یا اتاقک پیش‌ساخته قابل حمل) در آن واقع شده است. در صورتی که کالای قاچاق در توابع مال غیرمنقول یا مکان یا فضای مستقر در آن نگهداری شود، مال غیرمنقول اصلی محل نگهداری محسوب می‌شود.\nتبصره ۲ـ سهم اختصاصی یا سهم مشاعی مرتکب از محل نگهداری تا میزان معادل سه برابر معاملات متوسط اعلامی در ابتدای هر سال بر اساس ماده (۳) قانون برگزاری مناقصات و تبصره (۱) آن به نفع دولت ضبط می‌شود. چنانچه ارزش سهم اختصاصی یا مشاعی مرتکب کمتر از میزان مذکور باشد، صرفاً همان سهم ضبط می‌شود.\nتبصره ۳ـ چنانچه محل نگهداری ملک مرتکب نباشد و مالک آن را برای نگهداری کالای قاچاق در اختیار وی قرار داده باشد، به ترتیب تبصره (۲) عمل می‌شود. در غیر این صورت محل نگهداری ضبط نمی‌شود و مرتکب علاوه بر سایر مجازات‌ها به جزای نقدی معادل سه برابر حداکثر معاملات متوسط اعلامی محکوم می‌شود.\nتبصره ۴ـ چنانچه محل نگهداری سهم مشاعی از یک مال غیرمنقول یا محل تولید باشد، حکم ضبط آن به نحوی اجرا می‌شود که در فرایند تولید یا بهره‌برداری سایر مالکین مشاعی خللی ایجاد نشود. دولت مکلف است حداکثر ظرف سه ماه پس از اجرای حکم ضبط، آن را با رعایت تشریفات قانونی به بخش خصوصی واگذار نماید."},
                {"article":"23","heading":"ماده ۲۳ (الحاقی ۱۴۰۳/۱۲/۲۲)","text":"در مواردی که مجازات ضبط اموال به نفع دولت مشخص شده است، چنانچه معلوم شود اموال مورد استفاده در جرائم مذکور متعلق به دیگری بوده یا دیگری نسبت به آن صاحب حق باشد و آن اموال برای انجام افعال مجرمانه در اختیار مرتکب قرار نگرفته باشد، اموال مزبور به مالک یا صاحب حق مسترد و مرتکب معادل ارزش آن اموال به جزای نقدی محکوم می‌شود. همچنین چنانچه معلوم شود مجرم نسبت به دیگری دین حال دارد و اموال استفاده‌شده در ارتکاب جرم یا تهیه‌شده به منظور ارتکاب جرم متعلق به خود او و ناشی از جرم نیست، اموال وی معادل ارزش دین حال به طلبکار یا طلبکاران مسترد و مجرم معادل ارزش اموال مستردشده به جزای نقدی محکوم می‌شود.\nتبصره ـ چنانچه مالک اموال مورد استفاده را برای انجام افعال مجرمانه در اختیار مرتکب قرار نداده، لیکن از استفاده از اموال در این مقاصد مطلع بوده و با وجود امکان ممانعت یا اطلاع دادن به مراجع مسؤول خودداری کند، اموال مذکور به نفع دولت ضبط می‌شود."},
                {"article":"24","heading":"ماده ۲۴ (الحاقی ۱۴۰۳/۱۲/۲۲)","text":"مدت مجازات تکمیلی در خصوص جرائم موضوع این قانون تا پنج سال قابل اعمال است."},
                {"article":"25","heading":"ماده ۲۵ (الحاقی ۱۴۰۳/۱۲/۲۲)","text":"ارتکاب جرائم موضوع این قانون در فضای مجازی نیز مشمول مجازات مقرر برای آن رفتار در این قانون می‌شود."},
            ])
            for old_number, new_number in (("19","26"),("20","27"),("21","28")):
                item = dict(by_number[old_number])
                item["article"] = new_number
                item["heading"] = "ماده " + new_number + " (تغییر شماره به موجب اصلاحیه ۱۴۰۳)"
                articles.append(item)
            amended_texts = {
                "2": "مقصود از سلاح و مهمات در این قانون انواع سلاح‌های گرم و سرد جنگی و شکاری اعم از گلوله‌زنی و غیرگلوله‌زنی و مهمات یا قطعات مؤثر مربوط به آنها است.\nتبصره ۱ـ اسلحه لیزری و آن دسته از شبه‌سلاح‌هایی که به دلیل مشابهت و کاربرد، قابلیت جایگزینی سلاح را دارند از حیث احکام مندرج در این قانون، حسب مورد تابع احکام سلاح گرم قرار می‌گیرند و سلاح‌های آموزشی و بیهوش‌کننده تابع احکام سلاح شکاری می‌باشند.\nتبصره ۲ـ سلاح پی.سی.پی (PCP) بالاتر از چهل ژول، سلاح غیرمجاز محسوب می‌شود و از حیث احکام مندرج در این قانون، تابع احکام سلاح شکاری غیرمجاز است. هر شخصی که تا قبل از لازم‌الاجرا شدن این قانون این نوع سلاح را در اختیار دارد، مکلف است ظرف سه ماه پس از لازم‌الاجرا شدن دستورالعمل موضوع تبصره (۴) این ماده، آن را به وزارت دفاع و پشتیبانی نیروهای مسلح تحویل دهد؛ در این صورت از مجازات‌های مقرر در این قانون معاف است، مگر آنکه با سلاح مزبور مرتکب جرمی شده باشد که فقط به مجازات مقرر در قوانین مربوط به همان جرم محکوم می‌شود. در صورتی که دارنده با ارائه اسناد مثبته اثبات کند مالکیت و تصرفات وی به طور مجاز بوده است، وزارت مذکور مکلف است بهای کارشناسی سلاح را از محل درآمدهای حاصل از اجرای این قانون به وی پرداخت کند. در صورتی که دارنده پس از مهلت مذکور سلاح را داوطلبانه تحویل دهد، صرفاً مجازات نگهداری سلاح برای وی یک تا دو درجه تخفیف می‌یابد و سلاح به نفع دولت ضبط می‌شود؛ در صورت عدم تحویل داوطلبانه، مطابق احکام سلاح شکاری غیرمجاز مجازات می‌شود.\nتبصره ۳ـ سلاح پی.سی.پی (PCP) چهل ژول و پایین‌تر از چهل ژول از حیث احکام مندرج در این قانون و امکان صدور مجوز، تابع احکام و مقررات سلاح شکاری است. دارندگان پیشین مکلفند ظرف سه ماه پس از لازم‌الاجرا شدن دستورالعمل موضوع تبصره (۴)، طبق مقررات سلاح شکاری برای صدور پروانه حمل و نگهداری درخواست دهند. در صورت رد درخواست، دارنده مکلف است سلاح را به وزارت دفاع تحویل دهد و بهای کارشناسی آن پرداخت می‌شود. در صورت عدم اقدام و انقضای مهلت، چنانچه سلاح داوطلبانه تحویل شود مجازات نمی‌شود و صرفاً سلاح به نفع دولت ضبط می‌شود؛ در صورت عدم تحویل داوطلبانه، مطابق احکام سلاح شکاری غیرمجاز مجازات می‌شود.\nتبصره ۴ـ وزارت دفاع و پشتیبانی نیروهای مسلح مکلف است ظرف مدت یک ماه از لازم‌الاجرا شدن این قانون، دستورالعمل چگونگی و نحوه تحویل سلاح موضوع تبصره (۲) و حسب مورد پرداخت بهای آن و همچنین چگونگی صدور مجوز و نگهداری سلاح موضوع تبصره (۳) و حسب مورد پرداخت بهای سلاح‌های تحویل‌شده را تهیه کند و به تصویب ستاد کل نیروهای مسلح برساند.\nتبصره ۵ـ در صورتی که احراز شود دارنده سلاح به دلیل معاذیر قانونی یا شرعی، تکالیف مندرج در تبصره‌های (۲) یا (۳) را در مهلت سه‌ماهه انجام نداده است، مدت زمان معذوریت به مهلت مذکور اضافه می‌شود.",
                "5": "هر کس مرتکب قاچاق سلاح گرم یا سرد جنگی یا سلاح شکاری یا قطعات مؤثر یا مهمات آنها شود یا به طور غیرمجاز نسبت به ساخت، متصل کردن قطعات (مونتاژ)، فروش، توزیع یا عرضه آنها اقدام کند، به ترتیب زیر محکوم می‌شود: الف) سلاح سرد جنگی: حبس درجه شش و جزای نقدی پنج تا هفت برابر ارزش روز؛ ب) سلاح شکاری یا مهمات یا قطعات مؤثر آن: حبس درجه پنج و جزای نقدی پنج تا هفت برابر ارزش روز؛ پ) سلاح گرم سبک غیرخودکار: حبس درجه چهار و جزای نقدی پنج تا هفت برابر ارزش روز؛ ت) سلاح گرم سبک خودکار: حبس درجه سه و جزای نقدی پنج تا هفت برابر ارزش روز؛ ث) سلاح گرم نیمه‌سنگین و سنگین: حبس درجه دو و جزای نقدی پنج تا هفت برابر ارزش روز.\nتبصره ۱ـ در صورت تکرار جرم، حبس یک درجه تشدید و حداقل و حداکثر جزای نقدی یک‌ونیم برابر می‌شود و تخفیف جز در موارد ماده (۱۷) قابل اعمال نیست.\nتبصره ۲ـ مرجع ارزش‌گذاری وزارت دفاع و پشتیبانی نیروهای مسلح است.",
                "6": "هر شخصی که به طور غیرمجاز سلاح گرم یا سرد جنگی یا سلاح شکاری یا قطعات مؤثر یا مهمات آنها را نگهداری، حمل، پنهان، تحصیل یا خریداری کند یا با آنها معامله دیگری انجام دهد، به ترتیب زیر محکوم می‌شود: الف) سلاح سرد جنگی: حبس درجه هفت و جزای نقدی سه تا پنج برابر ارزش روز؛ ب) سلاح شکاری یا مهمات یا قطعات مؤثر آن: حبس درجه شش و جزای نقدی سه تا پنج برابر ارزش روز؛ پ) سلاح گرم سبک غیرخودکار: حبس درجه پنج و جزای نقدی سه تا پنج برابر ارزش روز؛ ت) سلاح گرم سبک خودکار: حبس درجه چهار و جزای نقدی سه تا پنج برابر ارزش روز؛ ث) سلاح گرم نیمه‌سنگین و سنگین: حبس درجه سه و جزای نقدی سه تا پنج برابر ارزش روز.\nتبصره ۱ـ آموزش یا تبلیغ درباره قاچاق، تحصیل، حمل، نگهداری، اختفا، خرید، فروش، ساخت، مونتاژ، تعمیر یا استفاده از سلاح‌ها، قطعات مؤثر، مهمات و مواد تحت کنترل، مستوجب حبس درجه شش است.\nتبصره ۲ـ در صورت تکرار جرم، حبس یک درجه تشدید و حداقل و حداکثر جزای نقدی یک‌ونیم برابر می‌شود و تخفیف جز در موارد ماده (۱۷) قابل اعمال نیست.",
                "7": "مجازات حبس جرائم موضوع مواد (۵) و (۶)، علاوه بر مجازات‌های نقدی مقرر، در موارد زیر یک درجه تشدید می‌شود: الف) بیش از ده قبضه سلاح سرد جنگی؛ ب) بیش از سه قبضه سلاح شکاری یا بیش از پانزده قطعه قطعات مؤثر یا بیش از چهارصد فشنگ؛ پ) بیش از سه قبضه سلاح گرم سبک غیرخودکار یا بیش از دوازده قطعه مؤثر یا بیش از دویست فشنگ؛ ت) بیش از یک قبضه سلاح گرم سبک خودکار یا بیش از ده قطعه مؤثر یا بیش از صد فشنگ؛ ث) بیش از یک قبضه سلاح گرم نیمه‌سنگین یا سنگین یا بیش از یک قطعه مؤثر یا بیش از یک فشنگ.",
                "8": "هر کس به طور غیرمجاز حرفه خود را تعمیر سلاح قرار دهد، در مورد سلاح گرم جنگی به حبس درجه پنج و در مورد سلاح شکاری یا سلاح سرد جنگی به حبس درجه شش محکوم می‌شود.\nتبصره ـ در صورت تکرار یا غیرمجاز بودن سلاح یا تقویت سلاح از طریق افزودن قطعه در جریان تعمیر، مجازات یک درجه تشدید می‌شود."
            }
            for item in articles:
                key = item["article"]
                if key in amended_texts:
                    item["text"] = amended_texts[key]
                    item["consolidation"] = {"status":"amended","status_label":"اصلاح‌شده به موجب قانون اصلاحی ۱۴۰۳/۱۲/۲۲","effective_date":"۱۴۰۴/۰۳/۰۲","source_url":"https://hemayatonline.ir/قانون-اصلاح-قانون-مجازات-قاچاق-اسلحه-و/"}
                elif key in {"19","20","21","22","23","24","25"}:
                    item["consolidation"] = {"status":"added","status_label":"الحاقی به موجب قانون اصلاحی ۱۴۰۳/۱۲/۲۲","effective_date":"۱۴۰۴/۰۳/۰۲"}
                elif key in {"26","27","28"}:
                    item["consolidation"] = {"status":"renumbered","status_label":"تغییر شماره به موجب قانون اصلاحی ۱۴۰۳/۱۲/۲۲","effective_date":"۱۴۰۴/۰۳/۰۲"}
            articles.sort(key=lambda item: int(item["article"]))
        if spec["key"] == "anti-narcotics-law-1367":
            anti_narcotics_status = {
                "10": {"status": "repealed", "status_label": "منسوخ", "note": "منبع متن تجمیعی Lawlex ماده ۱۰ را صریحاً منسوخ علامت‌گذاری کرده است؛ متن برای سابقه در آرشیو تاریخی نگهداری می‌شود."},
                "32": {"status": "repealed", "status_label": "منسوخ صریح", "effective_date": "۱۳۹۲/۱۲/۰۴", "note": "ماده ۳۲ به موجب ماده ۵۷۰ قانون آیین دادرسی کیفری مصوب ۱۳۹۲ نسخ صریح شده است؛ متن فقط در آرشیو تاریخی نگهداری می‌شود."},
                "32مکرر": {"status": "repealed", "status_label": "حذف‌شده؛ آرشیو تاریخی", "note": "منبع متن تجمیعی Lawlex این ماده را منسوخ/حذف‌شده معرفی می‌کند؛ برای تعیین دقیق مستند و تاریخ حذف باید متن اصلاحی رسمی ۱۳۶۸ مقابله شود."}
            }
            for item in articles:
                article_key = item["article"].translate(DIGITS).replace(" ", "")
                if article_key in anti_narcotics_status:
                    item["consolidation"] = anti_narcotics_status[article_key]
            articles = [
                item for item in articles
                if item["article"].translate(DIGITS).replace(" ", "") == "32مکرر"
                or (item["article"].translate(DIGITS).isdigit() and 1 <= int(item["article"].translate(DIGITS)) <= 46)
            ]
            # The source page's heading order is not numeric; normalize it before
            # creating both current and historical datasets.
            articles.sort(key=lambda item: (
                int(item["article"].translate(DIGITS).split("مکرر")[0].strip()),
                "مکرر" in item["article"]
            ))
        if spec["key"] == "computer-crimes-law-1388":
            # Lawlex exposes the complete 56-article act on one consolidated page.
            # Fetch it once to avoid 56 individual requests that trigger HTTP 429.
            base_articles = [
                item for item in articles
                if item["article"].translate(DIGITS).isdigit()
                and 1 <= int(item["article"].translate(DIGITS)) <= 56
                and item["text"].strip()
            ]
            by_number = {}
            for item in base_articles:
                number = int(item["article"].translate(DIGITS))
                if number not in by_number or len(item["text"]) > len(by_number[number]["text"]):
                    by_number[number] = item
            expected_base = set(range(1, 57))
            missing_base = sorted(expected_base - set(by_number))
            extra_base = sorted(set(by_number) - expected_base)
            if missing_base or extra_base or len(by_number) != 56:
                raise RuntimeError(
                    "computer-crimes-law-1388: consolidated page did not yield "
                    f"exactly 56 base articles; missing={missing_base}, extra={extra_base}"
                )
            articles = []
            for base_number in range(1, 57):
                item = dict(by_number[base_number])
                item["article"] = str(base_number + 728)
                item["source_url"] = spec["url"]
                item["source_article_number"] = base_number
                articles.append(item)
        if spec["key"] == "taazirat-book-five-1375":
            # Keep complete criminal law datasets searchable in the UI through computer-crime Article 783, with repealed procedure provisions distinctly labelled.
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
                "625": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۲/۰۲/۰۱",
                    "note": "مواد ۶۲۵ تا ۶۲۹ کتاب پنجم به موجب ماده ۷۲۸ قانون مجازات اسلامی مصوب ۱۳۹۲ نسخ صریح شده‌اند؛ مقررات دفاع مشروع در قانون مجازات اسلامی ۱۳۹۲ جایگزین چارچوب سابق شده است."
                },
                "626": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۲/۰۲/۰۱",
                    "note": "مواد ۶۲۵ تا ۶۲۹ کتاب پنجم به موجب ماده ۷۲۸ قانون مجازات اسلامی مصوب ۱۳۹۲ نسخ صریح شده‌اند."
                },
                "627": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۲/۰۲/۰۱",
                    "note": "مواد ۶۲۵ تا ۶۲۹ کتاب پنجم به موجب ماده ۷۲۸ قانون مجازات اسلامی مصوب ۱۳۹۲ نسخ صریح شده‌اند."
                },
                "628": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۲/۰۲/۰۱",
                    "note": "مواد ۶۲۵ تا ۶۲۹ کتاب پنجم به موجب ماده ۷۲۸ قانون مجازات اسلامی مصوب ۱۳۹۲ نسخ صریح شده‌اند."
                },
                "629": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۲/۰۲/۰۱",
                    "note": "مواد ۶۲۵ تا ۶۲۹ کتاب پنجم به موجب ماده ۷۲۸ قانون مجازات اسلامی مصوب ۱۳۹۲ نسخ صریح شده‌اند."
                },
                "642": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۱/۱۲/۰۱",
                    "note": "ماده ۶۴۲ به موجب بند ۹ ماده ۵۷ قانون حمایت خانواده مصوب ۱۳۹۱ نسخ صریح شده است؛ مقررات نفقه زوجه و اقارب باید با قانون حمایت خانواده و مقررات مربوط بررسی شود."
                },
                "645": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۱/۱۲/۰۱",
                    "note": "مواد ۶۴۵ و ۶۴۶ به موجب بند ۹ ماده ۵۷ قانون حمایت خانواده مصوب ۱۳۹۱ نسخ صریح شده‌اند."
                },
                "646": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۱/۱۲/۰۱",
                    "note": "مواد ۶۴۵ و ۶۴۶ به موجب بند ۹ ماده ۵۷ قانون حمایت خانواده مصوب ۱۳۹۱ نسخ صریح شده‌اند."
                },
                "660": {
                    "status": "repealed",
                    "status_label": "منسوخ؛ قانون خاص جایگزین",
                    "effective_date": "۱۳۹۶/۰۳/۱۰",
                    "note": "ماده ۶۶۰ به موجب ماده ۶ قانون مجازات استفاده‌کنندگان غیرمجاز از آب، برق، تلفن، فاضلاب و گاز مصوب ۱۳۹۶/۰۳/۱۰ نسخ صریح شده است؛ برای رفتارهای مشمول باید قانون خاص جایگزین بررسی شود."
                },
                "675": {
                    "status": "partially_repealed",
                    "status_label": "تبصره ۲ منسوخ",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "تبصره ۲ ماده ۶۷۵ که مجازات خاص شروع به جرائم فصل را تعیین می‌کرد، به موجب ماده ۱۵ قانون کاهش مجازات حبس تعزیری نسخ صریح شده است؛ متن اصلی ماده و تبصره ۱ باقی است."
                },
                "648": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۴/۰۴",
                    "note": "جزای نقدی ماده ۶۴۸ به موجب تصویب‌نامه هیئت وزیران مورخ ۱۴۰۳/۰۴/۰۴ به ۶۶ میلیون تا ۲۰۰ میلیون ریال تعدیل شده است؛ این تغییر مبلغ جزای نقدی است، نه نسخ یا اصلاح عنوان جرم."
                },
                "650": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۴/۰۴",
                    "note": "جزای نقدی ماده ۶۵۰ به موجب تصویب‌نامه هیئت وزیران مورخ ۱۴۰۳/۰۴/۰۴ به ۸۲/۵ میلیون تا ۳۳۰ میلیون ریال تعدیل شده است."
                },
                "672": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۴/۰۴",
                    "note": "جزای نقدی ماده ۶۷۲ به موجب تصویب‌نامه هیئت وزیران مورخ ۱۴۰۳/۰۴/۰۴ به ۱۶۵ میلیون تا ۸۲۵ میلیون ریال تعدیل شده است."
                },
                "676": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در ۱۳۹۹",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۷۶ به موجب قانون کاهش مجازات حبس تعزیری اصلاح شده است؛ آتش‌زدن سایر اشیای منقول متعلق به دیگری مستوجب حبس سه ماه تا یک سال و شش ماه است."
                },
                "678": {
                    "status": "base_text",
                    "status_label": "متن پایه؛ حکم تشدیدی خاص",
                    "note": "ماده ۶۷۸ متن پایه خود را حفظ کرده است و در صورت ارتکاب جرائم مواد ۶۷۶ یا ۶۷۷ به وسیله مواد منفجره، حبس دو تا پنج سال مقرر می‌کند."
                },
                "679": {
                    "status": "fine_amount_adjusted",
                    "status_label": "اصلاح‌شده در ۱۴۰۳؛ جزای نقدی تعدیل‌شده",
                    "effective_date": "۱۴۰۳/۰۳/۳۰؛ تعدیل مبلغ در ۱۴۰۳/۰۴/۰۴",
                    "note": "ماده ۶۷۹ به موجب اصلاحیه ۱۴۰۳/۰۳/۳۰، حبس ۴۵ روز و ۱۲ ساعت تا سه ماه یا جزای نقدی را مقرر کرده است؛ مبلغ جزای نقدی طبق تصویب‌نامه تعدیل ۱۴۰۳ به ۵۰ تا ۸۲/۵ میلیون ریال رسیده است. رفتار باید عمدی و بدون ضرورت باشد."
                },
                "680": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۴/۰۴",
                    "note": "جزای نقدی ماده ۶۸۰ به موجب تصویب‌نامه تعدیل مبالغ ۱۴۰۳ به ۶۶ میلیون تا ۸۲۵ میلیون ریال افزایش یافته است. در شکار جانوران وحشی حمایت‌شده، مواد ۱۰ تا ۱۲ قانون شکار و صید به‌عنوان قانون خاص و مؤخر باید بررسی شوند؛ نظریه مشورتی ۷/۹۸/۵۶۰ در فرض شکار قوچ و میش حمایت‌شده، بند الف ماده ۱۲ قانون شکار و صید را قابل اعمال دانسته است. این نظریه مشورتی الزام‌آور نیست."
                },
                "682": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۸۲ به موجب قانون کاهش مجازات حبس تعزیری اصلاح شده است؛ مجازات حبس از چهل‌وپنج روز تا یک سال تعیین شده است. عنصر علم مرتکب و شرط ورود ضرر به دیگری در متن ماده باقی است."
                },
                "684": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۸۴ به موجب قانون کاهش مجازات حبس تعزیری اصلاح شده است؛ مجازات حبس به حبس درجه شش تبدیل شده و شلاق تا ۷۴ ضربه در متن اصلاحی باقی است؛ تبصره از این تغییر مستثناست؛ متن تبصره باید جداگانه با متن رسمی اصلاحیه مقابله شود."
                },
                "685": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۴/۰۴",
                    "note": "جزای نقدی ماده ۶۸۵ به موجب تصویب‌نامه هیئت وزیران مورخ ۱۴۰۳/۰۴/۰۴ به ۵۰ میلیون تا ۸۲/۵ میلیون ریال تعدیل شده است."
                },
                "686": {
                    "status": "repealed",
                    "status_label": "منسوخ؛ حکم جایگزین در قانون فضای سبز",
                    "effective_date": "۱۳۸۷/۱۲/۱۴",
                    "note": "ماده ۶۸۶ به موجب ماده ۴ قانون اصلاح لایحه قانونی حفظ و گسترش فضای سبز در شهرها مصوب ۱۳۸۷/۱۲/۱۴ نسخ صریح شده و حکم موضوع آن در ماده ۶ اصلاحی لایحه قانونی مزبور دنبال می‌شود."
                },
                "687": {
                    "status": "partially_repealed",
                    "status_label": "تبصره ۲ منسوخ",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "تبصره ۲ ماده ۶۸۷ درباره مجازات شروع به جرم، به موجب ماده ۱۵ قانون کاهش مجازات حبس تعزیری نسخ صریح شده است؛ متن اصلی ماده و تبصره ۱ باقی است."
                },
                "688": {
                    "status": "amended",
                    "status_label": "تبصره ۱ اصلاح‌شده؛ متن اصلی باقی",
                    "effective_date": "۱۳۷۶/۰۵/۰۸",
                    "note": "تبصره ۱ ماده ۶۸۸ به موجب اصلاحیه مورخ ۱۳۷۶/۰۵/۰۸ اصلاح شده است؛ تعیین مرجع تشخیص تهدید علیه بهداشت عمومی و آلودگی محیط زیست و اعلام جرم حسب مورد بر عهده وزارت بهداشت، سازمان حفاظت محیط زیست و سازمان دامپزشکی است. متن اصلی ماده و تبصره ۲ باید جداگانه حفظ شوند."
                },
                "690": {
                    "status": "amended_by_cross_reference",
                    "status_label": "اثر ماده ۱۰۴ در املاک خصوصی؛ بدون اصلاح مستقیم متن",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۹۰ در فرضی که موضوع جرم املاک و اراضی متعلق به اشخاص خصوصی باشد، در فهرست جرائم قابل گذشت ماده ۱۰۴ قرار گرفته است؛ اصلاح ماده ۱۰۴ در ۱۴۰۳/۰۲/۲۵ این عنوان را حذف نکرد. در فرض شمول ماده ۱۰۴، حداقل و حداکثر حبس تعزیری درجه چهار تا هشت به نصف تقلیل می‌یابد. این اثر به املاک و اراضی خصوصی محدود است و نباید به اراضی عمومی، دولتی یا ملی تعمیم داده شود؛ متن ماده ۶۹۰ مستقیماً اصلاح نشده است."
                },
                "692": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "مجازات ماده ۶۹۲ به موجب قانون کاهش مجازات حبس تعزیری به حبس از چهل‌وپنج روز تا شش ماه اصلاح شد."
                },
                "693": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "مجازات ماده ۶۹۳ به موجب قانون کاهش مجازات حبس تعزیری به حبس از سه ماه تا یک سال اصلاح شد."
                },
                "694": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "مجازات ماده ۶۹۴ به موجب قانون کاهش مجازات حبس تعزیری اصلاح شد؛ در فرض عادی سه ماه تا یک سال و شش ماه و در فرض تعدد مرتکبان همراه با حمل سلاح شش ماه تا سه سال حبس مقرر است."
                },
                "697": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۹۷ اصلاح شد؛ مجازات اصلی به جزای نقدی درجه شش تبدیل و تبصره مربوط به اشاعه فحشا افزوده شد."
                },
                "698": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۹۸ اصلاح شد؛ دامنه حبس به یک ماه تا یک سال کاهش یافت."
                },
                "699": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۹۹ اصلاح شد؛ مجازات حبس به سه ماه تا یک سال و شش ماه تغییر یافت."
                },
                "700": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۷۰۰ اصلاح شد؛ مجازات حبس به پانزده روز تا سه ماه تغییر یافت."
                },
                "716": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۷۱۶ به موجب قانون کاهش مجازات حبس تعزیری اصلاح شده است؛ مجازات حبس به یک تا سه ماه کاهش یافته و پرداخت دیه در صورت مطالبه باقی است."
                },
                "717": {
                    "status": "amended",
                    "status_label": "اصلاح‌شده در قانون کاهش مجازات حبس تعزیری",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۷۱۷ به موجب قانون کاهش مجازات حبس تعزیری اصلاح شده است؛ مجازات حبس به پانزده تا هفتاد و پنج روز کاهش یافته و پرداخت دیه در صورت مطالبه باقی است."
                },
                "722": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۴/۰۴",
                    "note": "جزای نقدی ماده ۷۲۲ به موجب تصویب‌نامه تعدیل مبالغ ۱۴۰۳ به ۱۶/۵ تا ۳۳ میلیون ریال تغییر یافته است؛ تکلیف اعلام فوری سرقت یا مفقودی و عناصر تخلف تغییر نکرده است."
                },
                "723": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۴/۰۴",
                    "note": "حداکثر جزای نقدی نوبت نخست رانندگی بدون گواهینامه یا برخلاف منع قضایی به ۳۳ میلیون ریال تعدیل شده است؛ مجازات تکرار در متن ماده همچنان حبس دو تا شش ماه است."
                },
                "724": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۴/۰۴",
                    "note": "جزای نقدی ماده ۷۲۴ به ۶/۶ تا ۳۳ میلیون ریال تعدیل شده است؛ رفتار مربوط به دستکاری عمدی دستگاه ثبت سرعت و مجازات حبس در صورت تکرار، جدا از تعدیل مبلغ باقی است."
                },
                "726": {
                    "status": "repealed",
                    "status_label": "منسوخ صریح",
                    "effective_date": "۱۳۹۲/۰۲/۰۱",
                    "note": "مواد ۷۲۶ تا ۷۲۸ کتاب پنجم به موجب ماده ۷۲۸ قانون مجازات اسلامی مصوب ۱۳۹۲ صریحاً نسخ شده‌اند؛ متن تاریخی این ماده نباید به‌عنوان حکم جاری نمایش داده شود."
                },
                "727": {
                    "status": "repealed",
                    "status_label": "منسوخ صریح",
                    "effective_date": "۱۳۹۲/۰۲/۰۱",
                    "note": "مواد ۷۲۶ تا ۷۲۸ کتاب پنجم به موجب ماده ۷۲۸ قانون مجازات اسلامی مصوب ۱۳۹۲ صریحاً نسخ شده‌اند."
                },
                "728": {
                    "status": "repealed",
                    "status_label": "منسوخ صریح",
                    "effective_date": "۱۳۹۲/۰۲/۰۱",
                    "note": "ماده ۷۲۸ کتاب پنجم به موجب ماده ۷۲۸ قانون مجازات اسلامی مصوب ۱۳۹۲ صریحاً نسخ شده است."
                },
                "730": {
                    "status": "fine_amount_adjusted",
                    "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳",
                    "effective_date": "۱۴۰۳/۰۳/۳۰",
                    "note": "ماده ۲ قانون جرائم رایانه‌ای (ماده ۷۳۰ در شماره‌گذاری پیوسته کتاب پنجم) در بخش جزای نقدی به موجب اصلاحات ۱۴۰۳/۰۳/۳۰ تعدیل شده است؛ حبس شش ماه تا دو سال باقی است و جزای نقدی از ۸۲/۵ میلیون تا ۵۰۰ میلیون ریال مقرر شده است."
                },
                "666": {
                    "status": "repealed",
                    "status_label": "منسوخ",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۶۶ و تبصره آن به‌صراحت به موجب ماده ۱۵ قانون کاهش مجازات حبس تعزیری نسخ شده‌اند."
                },
                "677": {
                    "status": "conditionally_amended_with_adjusted_threshold",
                    "status_label": "تبدیل مشروط به جزای نقدی؛ آستانه تعدیل‌شده",
                    "effective_date": "۱۳۹۹/۰۲/۲۳؛ تعدیل معیار در ۱۴۰۳/۰۴/۰۴",
                    "note": "بند «ت» ماده ۱ قانون کاهش مجازات حبس تعزیری، معیار اولیه خسارت یکصد میلیون ریال یا کمتر را مقرر کرد. مطابق تصویب‌نامه هیئت وزیران مورخ ۱۴۰۳/۰۴/۰۴ و نظریه مشورتی ۷/۱۴۰۴/۵۱۶ مورخ ۱۴۰۴/۰۹/۱۷، رقم معیارِ تعدیل‌شده برای اعمال تبدیل، سی‌وسه میلیون ریال یا کمتر است. مبلغ ۳۳۰ میلیون ریالِ درج‌شده در تصویب‌نامه، جزای نقدی تعدیل‌شده موضوع ماده است و نباید با آستانه خسارت ۳۳ میلیون ریالی خلط شود."
                },
                "655": {
                    "status": "repealed",
                    "status_label": "منسوخ؛ حکم خاص شروع به سرقت",
                    "effective_date": "۱۳۹۹/۰۲/۲۳",
                    "note": "ماده ۶۵۵ و حکم خاص مجازات شروع به سرقت‌های مذکور در مواد قبل، به موجب ماده ۱۵ قانون کاهش مجازات حبس تعزیری صریحاً نسخ شده است. شروع به سرقت باید با قواعد عمومی شروع به جرم، از جمله ماده ۱۲۲ قانون مجازات اسلامی و شرایط آن، بررسی شود."
                },
                "656": {
                    "status": "amended_and_procedural_classification_changed",
                    "status_label": "اصلاح متن در ۱۳۹۹؛ خروج از ماده ۱۰۴ در ۱۴۰۳",
                    "effective_date": "۱۳۹۹/۰۲/۲۳؛ ۱۴۰۳/۰۴/۰۸",
                    "note": "متن و مجازات ماده ۶۵۶ به موجب قانون کاهش مجازات حبس تعزیری ۱۳۹۹ اصلاح شد. سپس با قانون اصلاح ماده ۱۰۴ مصوب ۱۴۰۳/۰۲/۲۵، این عنوان از فهرست جرائم قابل گذشت ماده ۱۰۴ حذف شد. جرم‌انگاری باقی است؛ دو اثر اصلاح متن و تغییر وصف قابل گذشت بودن باید جداگانه دیده شوند."
                },
                "657": {
                    "status": "amended_and_procedural_classification_changed",
                    "status_label": "اصلاح متن در ۱۳۹۹؛ خروج از ماده ۱۰۴ در ۱۴۰۳",
                    "effective_date": "۱۳۹۹/۰۲/۲۳؛ ۱۴۰۳/۰۴/۰۸",
                    "note": "متن و مجازات ماده ۶۵۷ به موجب قانون کاهش مجازات حبس تعزیری ۱۳۹۹ اصلاح شد. سپس با قانون اصلاح ماده ۱۰۴ مصوب ۱۴۰۳/۰۲/۲۵، این عنوان از فهرست جرائم قابل گذشت ماده ۱۰۴ حذف شد. جرم‌انگاری باقی است؛ دو اثر اصلاح متن و تغییر وصف قابل گذشت بودن باید جداگانه دیده شوند."
                },
                "661": {
                    "status": "amended_and_procedural_classification_changed",
                    "status_label": "اصلاح متن در ۱۳۹۹؛ خروج از ماده ۱۰۴ در ۱۴۰۳",
                    "effective_date": "۱۳۹۹/۰۲/۲۳؛ ۱۴۰۳/۰۴/۰۸",
                    "note": "متن و مجازات ماده ۶۶۱ به موجب قانون کاهش مجازات حبس تعزیری ۱۳۹۹ اصلاح شد. سپس با قانون اصلاح ماده ۱۰۴ مصوب ۱۴۰۳/۰۲/۲۵، این عنوان از فهرست جرائم قابل گذشت ماده ۱۰۴ حذف شد. جرم‌انگاری باقی است؛ دو اثر اصلاح متن و تغییر وصف قابل گذشت بودن باید جداگانه دیده شوند."
                },
                "665": {
                    "status": "amended_and_procedural_classification_changed",
                    "status_label": "اصلاح متن در ۱۳۹۹؛ خروج از ماده ۱۰۴ در ۱۴۰۳",
                    "effective_date": "۱۳۹۹/۰۲/۲۳؛ ۱۴۰۳/۰۴/۰۸",
                    "note": "متن و مجازات ماده ۶۶۵ به موجب قانون کاهش مجازات حبس تعزیری ۱۳۹۹ اصلاح شد. سپس با قانون اصلاح ماده ۱۰۴ مصوب ۱۴۰۳/۰۲/۲۵، این عنوان از فهرست جرائم قابل گذشت ماده ۱۰۴ حذف شد. جرم‌انگاری باقی است؛ دو اثر اصلاح متن و تغییر وصف قابل گذشت بودن باید جداگانه دیده شوند."
                },
            }
            for item in articles:
                item_number = item["article"].translate(DIGITS)
                if item_number in consolidation:
                    item["consolidation"] = consolidation[item_number]
        if spec["key"] == "computer-crimes-law-1388":
            cyber_consolidation = {
                "729": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۲۹ به ۶۶ تا ۲۶۴ میلیون ریال تعدیل شده است؛ حبس مقرر در متن پایه نیز باید همراه آن خوانده شود."},
                "730": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۳۰ به ۸۲/۵ تا ۵۰۰ میلیون ریال تعدیل شده است؛ حبس مقرر در متن پایه نیز باید همراه آن خوانده شود."},
                "731": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی بند الف ماده ۷۳۱ به ۲۰۰ تا ۶۰۰ میلیون ریال تعدیل شده است؛ حبس بندهای ب و ج بدون تغییر در متن باقی است."},
                "732": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۳۲ به ۸۲/۵ تا ۵۰۰ میلیون ریال تعدیل شده است."},
                "733": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۳۳ به ۵۰ تا ۳۳۰ میلیون ریال تعدیل شده است؛ عنصر تقصیر مأمور و شرایط مقرر در ماده باید احراز شود."},
                "734": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۳۴ به ۱۶۵ تا ۸۲۵ میلیون ریال تعدیل شده است؛ متن جرم جعل رایانه‌ای باقی است."},
                "735": {"status": "base_text", "status_label": "متن پایه؛ ارجاع به ماده ۷۳۴", "note": "استفاده آگاهانه از داده‌ها، کارت‌ها یا تراشه‌های مجعول، با ارجاع به مجازات ماده ۷۳۴."},
                "736": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۳۶ به ۸۲/۵ تا ۳۳۰ میلیون ریال تعدیل شده است."},
                "737": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۳۷ به ۸۲/۵ تا ۳۳۰ میلیون ریال تعدیل شده است."},
                "738": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۳۸ به ۶۶ تا ۲۶۴ میلیون ریال تعدیل شده است."},
                "739": {"status": "base_text", "status_label": "متن پایه؛ جرم علیه خدمات ضروری عمومی", "note": "در صورت ارتکاب جرائم مواد ۷۳۶ تا ۷۳۸ علیه سامانه‌های ارائه‌دهنده خدمات ضروری عمومی با قصد به خطر انداختن امنیت و آسایش عمومی، مجازات خاص مقرر در ماده اعمال می‌شود."},
                "740": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳؛ دو فرض مستقل", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "به موجب پیوست تصویب‌نامه ۵۶۲۶۱/ت۶۲۲۹۸هـ، در فرض باقی ماندن عین داده نزد صاحب آن، جزای نقدی ۲۰ تا ۱۶۵ میلیون ریال و در فرض عدم باقی ماندن عین داده، جزای نقدی ۶۶ تا ۲۶۴ میلیون ریال است؛ در فرض دوم حبس ۹۱ روز تا یک سال نیز در متن ماده باقی است. دو فرض و دو بازه نباید با هم ادغام شوند."},
                "741": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۴۱ به ۱۶۵ تا ۸۲۵ میلیون ریال تعدیل شده است؛ رد مال نیز در متن ماده پیش‌بینی شده است."},
                "742": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۴۲ به ۵۰ تا ۳۳۰ میلیون ریال و جزای نقدی تبصره ۲ به ۱۶/۵ تا ۶۶ میلیون ریال تعدیل شده است؛ متن ماده و تبصره‌ها باید جداگانه خوانده شوند."},
                "743": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "مبالغ جزای نقدی بندهای الف و ب و حکم محتویات مبتذل به موجب تعدیل ۱۴۰۳ تغییر کرده‌اند؛ استثنای مقاصد علمی و مصلحت عقلایی در تبصره باید لحاظ شود."},
                "744": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۴۴ به ۵۰ تا ۳۳۰ میلیون ریال تعدیل شده است؛ تغییر یا تحریف صوت، تصویر یا فیلم باید عرفاً موجب هتک حیثیت باشد."},
                "745": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۴۵ به ۶۶ تا ۵۰۰ میلیون ریال تعدیل شده است؛ انتشار بدون رضایت محتوای خصوصی با شرایط ضرر یا هتک حیثیت بررسی می‌شود."},
                "746": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۴۶ به ۶۶ تا ۵۰۰ میلیون ریال تعدیل شده است؛ قصد اضرار یا تشویش اذهان از عناصر ماده است."},
                "747": {"status": "base_text", "status_label": "متن پایه؛ مسئولیت کیفری شخص حقوقی", "note": "شرایط انتساب جرم رایانه‌ای به شخص حقوقی و رابطه رفتار مدیر یا کارکنان با منافع شخص حقوقی را مقرر می‌کند؛ مسئولیت شخص حقیقی مرتکب نیز مستقل باقی است."},
                "748": {"status": "base_text", "status_label": "متن پایه؛ ضمانت اجراهای شخص حقوقی", "note": "ضمانت اجراهای مالی، تعطیلی موقت یا انحلال شخص حقوقی با توجه به حداکثر حبس جرم پایه و تکرار پیش‌بینی شده است."},
                "749": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "مبالغ جزای نقدی مراتب اول و دوم به ترتیب به ۲۰۰ تا ۸۲۵ میلیون ریال و ۳۳۰ میلیون تا ۳/۳ میلیارد ریال تعدیل شده‌اند؛ سایر ضمانت اجراها باید با متن ماده تطبیق داده شوند."},
                "750": {"status": "base_text", "status_label": "متن پایه؛ کارگروه تعیین مصادیق", "note": "تشکیل و وظایف کارگروه تعیین مصادیق محتوای مجرمانه را مقرر می‌کند؛ فهرست مصادیق محتوای مجرمانه پیوست یا متن خود ماده نیست."},
                "751": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "مبالغ جزای نقدی مراتب اول و دوم به ترتیب به ۲۰۰ تا ۸۲۵ میلیون ریال و ۳۳۰ میلیون تا ۳/۳ میلیارد ریال تعدیل شده‌اند."},
                "752": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۵۲ به ۳۳۰ میلیون تا ۳/۳ میلیارد ریال تعدیل شده است."},
                "753": {"status": "fine_amount_adjusted", "status_label": "جزای نقدی تعدیل‌شده در ۱۴۰۳", "effective_date": "۱۴۰۳/۰۴/۰۴", "note": "جزای نقدی ماده ۷۵۳ به ۶۶ تا ۲۶۴ میلیون ریال تعدیل شده است؛ موضوع ماده ابزارها و داده‌های اختصاصاً مورد استفاده برای ارتکاب جرائم رایانه‌ای و آموزش‌های مشمول است."},
                "754": {"status": "base_text", "status_label": "متن پایه؛ تشدید مجازات", "note": "در اوضاع احوال احصاشده از جمله ارتکاب توسط کارکنان عمومی، متصدیان شبکه، علیه سامانه‌های عمومی، سازمان‌یافتگی یا گستردگی، تشدید مجازات را مقرر می‌کند."},
                "755": {"status": "base_text", "status_label": "متن پایه؛ محرومیت از خدمات الکترونیکی", "note": "در صورت تکرار جرم بیش از دو بار، امکان محرومیت قضایی از برخی خدمات الکترونیکی عمومی را با مدت‌های مقرر فراهم می‌کند."},
            }
            for item in articles:
                item_number = item["article"].translate(DIGITS)
                if item_number in cyber_consolidation:
                    item["consolidation"] = cyber_consolidation[item_number]
                elif 756 <= int(re.match(r"\d+", item_number).group()) <= 779:
                    item["consolidation"] = {
                        "status": "repealed",
                        "status_label": "منسوخ صریح؛ مقررات آیین دادرسی کیفری",
                        "effective_date": "۱۳۹۴/۰۴/۰۱",
                        "note": "مواد ۷۵۶ تا ۷۷۹ بخش آیین دادرسی قانون جرایم رایانه‌ای به موجب ماده ۶۹۸ قانون آیین دادرسی کیفری مصوب ۱۳۹۲/۱۲/۰۴ از تاریخ لازم‌الاجرا شدن قانون آیین دادرسی کیفری نسخ صریح شده‌اند. برای تشریفات جاری باید مواد مرتبط قانون آیین دادرسی کیفری و مقررات ادله الکترونیکی بررسی شود."
                    }
                elif item_number == "780":
                    item["consolidation"] = {
                        "status": "base_text",
                        "status_label": "قاعده تکمیلی ارجاع به قوانین جزایی",
                        "note": "اگر سامانه رایانه‌ای یا مخابراتی وسیله ارتکاب جرمی باشد که در قانون جرایم رایانه‌ای برای آن مجازات خاص پیش‌بینی نشده، قانون جزایی مربوط اعمال می‌شود. تبصره نیز در نبود تشریفات خاص، ارجاع به قانون آیین دادرسی کیفری را مقرر می‌کند."
                    }
                elif item_number == "781":
                    item["consolidation"] = {
                        "status": "base_text",
                        "status_label": "قاعده اختیار تعدیل دوره‌ای جزای نقدی",
                        "note": "ماده ۷۸۱ مبنای قانونی تعدیل دوره‌ای جزاهای نقدی این قانون است. مبالغ جاری باید از تصویب‌نامه لازم‌الاجرای هیئت وزیران و پیوست ماده‌محور آن استخراج شوند؛ خود این ماده مبلغ مجازات مستقلی تعیین نمی‌کند."
                    }
                elif item_number == "782":
                    item["consolidation"] = {
                        "status": "implemented_regulatory_mandate",
                        "status_label": "تکلیف آیین‌نامه‌ای اجراشده",
                        "effective_date": "۱۳۹۳/۰۵/۱۲",
                        "note": "تکلیف تدوین آیین‌نامه جمع‌آوری و استنادپذیری ادله الکترونیکی اجرا شده و آیین‌نامه ۴۸ ماده‌ای در ۱۳۹۳/۰۵/۱۲ به تصویب رئیس قوه قضائیه رسیده است. متن ماده ۷۸۲ به‌عنوان مبنای تصویب آیین‌نامه حفظ می‌شود و برای قواعد اجرایی باید به متن مستقل آیین‌نامه ارجاع داد."
                    }
                elif item_number == "784":
                    item["consolidation"] = {
                        "status": "final_repeal_clause",
                        "status_label": "ماده پایانی؛ نسخ قوانین و مقررات مغایر",
                        "note": "ماده ۷۸۴ حکم پایانی قانون درباره ملغی بودن قوانین و مقررات مغایر است. این ماده خود منسوخ نیست؛ دامنه نسخ آن باید با قواعد تعارض و قوانین مؤخر سنجیده شود."
                    }
        if spec["key"] == "cheque-issuance-law-1355":
            # Preserve the consolidated statutory text; annotate only changes supported by the cited amendment texts.
            cheque_status = {
                "1": {"status":"partially_amended","status_label":"الحاق تبصره درباره چک الکترونیکی در ۱۳۹۷","effective_date":"۱۳۹۷/۰۸/۱۳","note":"تبصره مربوط به شمول مقررات چک بر چک الکترونیکی (داده‌پیام) به ماده ۱ الحاق شده است."},
                "4": {"status":"amended","status_label":"اصلاح‌شده به موجب اصلاحیه ۱۳۹۷","effective_date":"۱۳۹۷/۰۸/۱۳","note":"ماده ۴ درباره ثبت عدم پرداخت در سامانه یکپارچه بانک مرکزی، کد رهگیری و گواهی عدم پرداخت اصلاح شده است."},
                "5": {"status":"amended","status_label":"اصلاح‌شده به موجب اصلاحیه ۱۳۹۷","effective_date":"۱۳۹۷/۰۸/۱۳","note":"ماده ۵ درباره پرداخت موجودی و ثبت کسری مبلغ چک در سامانه یکپارچه بانک مرکزی اصلاح شده است."},
                "6": {"status":"amended","status_label":"اصلاح‌شده در ۱۳۹۷ و ۱۴۰۰","effective_date":"۱۳۹۷/۰۸/۱۳؛ ۱۴۰۰/۰۱/۲۹","note":"ماده ۶ در اصلاحیه ۱۳۹۷ با سازوکار صیاد و اعتبارسنجی بازنویسی شد؛ قانون اصلاح قانون صدور چک مصوب ۱۴۰۰ عبارت‌های مربوط به مدت اعتبار دسته‌چک و حداکثر سه‌سال اعتبار چک را از این ماده حذف کرد."},
                "7": {"status":"amended","status_label":"اصلاح‌شده در ۱۳۸۲ و تعدیل‌شده در ۱۴۰۳","effective_date":"۱۳۸۲/۰۶/۰۲؛ ۱۴۰۳/۰۳/۳۰","note":"ماده ۷ اصلاحیه ۱۳۸۲ را دارد و مبالغ ریالی جزای نقدی/حدود مقرر آن در اصلاحیه ۱۴۰۳ تعدیل شده‌اند. ارقام باید با تصویب‌نامه تعدیل مبالغ جزای نقدی و متن رسمی ماده تطبیق داده شوند."},
                "21": {"status":"amended","status_label":"اصلاح‌شده به موجب اصلاحیه ۱۳۹۷","effective_date":"۱۳۹۷/۰۸/۱۳","note":"ماده ۲۱ و تبصره ۱ آن در اصلاحیه ۱۳۹۷ با تکالیف سامانه‌ای و دسترسی برخط اصلاح شده‌اند."},
                "21مکرر": {"status":"amended","status_label":"الحاقی ۱۳۹۷؛ تبصره ۱ اصلاحی ۱۴۰۰","effective_date":"۱۳۹۷/۰۸/۱۳؛ ۱۴۰۰/۰۱/۲۹","note":"ماده ۲۱ مکرر در ۱۳۹۷ الحاق و تبصره ۱ آن در ۱۴۰۰ درباره دسته‌چک‌های ارائه‌شده پس از پایان اسفند ۱۳۹۹ و ثبت مالکیت در صیاد اصلاح شده است."},
                "23": {"status":"added","status_label":"الحاقی به موجب اصلاحیه ۱۳۹۷","effective_date":"۱۳۹۷/۰۸/۱۳","note":"ماده ۲۳ درباره امکان درخواست صدور اجرائیه از دادگاه صالح بر پایه گواهی عدم پرداخت و شرایط آن به قانون الحاق شده است."},
                "24": {"status":"added","status_label":"الحاقی به موجب قانون اصلاح قانون صدور چک ۱۴۰۰","effective_date":"۱۴۰۰/۰۱/۲۹","note":"ماده ۲۴ درباره احکام چک تضمین‌شده به موجب ماده ۳ قانون اصلاح قانون صدور چک مصوب ۱۴۰۰ الحاق شده است."},
                "25": {"status":"renumbered","status_label":"تغییر شماره از ۲۴ به ۲۵ در ۱۴۰۰","effective_date":"۱۴۰۰/۰۱/۲۹","note":"ماده ۲۴ پیشین قانون به موجب ماده ۳ قانون اصلاح قانون صدور چک مصوب ۱۴۰۰ به ماده ۲۵ تغییر شماره یافته است."}
            }
            for item in articles:
                item_number = item["article"].translate(DIGITS).replace(" ", "")
                if item_number in cheque_status:
                    item["consolidation"] = cheque_status[item_number]
            articles.sort(key=lambda item: (int(re.match(r"\\d+", item["article"].translate(DIGITS)).group()), "مکرر" in item["article"]))
        # Preserve a separate historical archive before removing expressly repealed provisions
        # from the current-law dataset. This keeps source text available without presenting it as law in force.
        if spec["key"] in {"taazirat-book-five-1375", "computer-crimes-law-1388", "anti-narcotics-law-1367"}:
            historical_articles = [dict(item) for item in articles]
            historical_numbers = sorted({
                int(re.match(r"\d+", item["article"].translate(DIGITS)).group())
                for item in historical_articles
            })
            historical_expected = set(range(spec["start_number"], spec["max_number"] + 1))
            historical_missing = sorted(historical_expected - set(historical_numbers))
            historical_payload = {
                "format": "vakeelyar-criminal-law-historical-articles",
                "version": 1,
                "title": spec["name"] + "؛ آرشیو تاریخی شامل مواد منسوخ",
                "source_url": spec["url"],
                "retrieved_at": stamp,
                "article_count": len(historical_articles),
                "coverage": {
                    "start_number": spec["start_number"],
                    "expected_final_number": spec["max_number"],
                    "present_base_numbers": len(historical_numbers),
                    "missing_base_numbers": historical_missing,
                    "note": "این آرشیو برای سابقه و پژوهش است؛ وجود ماده در این فایل به معنی اعتبار و لازم‌الاجرا بودن آن نیست."
                },
                "verification": spec["verification"],
                "status": "historical_source_text_includes_repealed_provisions_not_current_law",
                "articles": historical_articles,
            }
            historical_target = OUT / f'{spec["key"]}-historical-articles.json'
            historical_target.write_text(
                json.dumps(historical_payload, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8"
            )
            print(f'{historical_target.relative_to(ROOT)}: {len(historical_articles)} historical articles')
        # Exclude provisions explicitly marked as repealed from the current-law library.
        # Partially repealed articles remain only when their main operative text survives.
        articles = [item for item in articles if (item.get("consolidation") or {}).get("status") != "repealed"]
        if len(articles) < spec["minimum"]:
            raise RuntimeError(f'{spec["key"]}: parsed only {len(articles)} current articles; expected at least {spec["minimum"]}.')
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
