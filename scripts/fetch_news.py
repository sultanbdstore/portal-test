#!/usr/bin/env python3
"""Fetch RSS/Atom feeds listed in scripts/feeds.json and write data/news.json.

Only the headline, a short plain-text excerpt, the source name, the date and the link to the
ORIGINAL article are stored. Readers click through to the publisher's site for the full story.
Add/remove feeds by editing scripts/feeds.json. Feeds that fail are skipped (see the Actions log).
"""
import json, re, sys, html, hashlib, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_cands = [ROOT / "scripts" / "feeds.json", Path(__file__).resolve().parent / "feeds.json", ROOT / "feeds.json"]
_feeds = next((c for c in _cands if c.exists()), None)
# If feeds.json cannot be found, the built-in list below is used, so the script always works.
BUILTIN_FEEDS = r'''[
 {
  "name": "BBC News বাংলা",
  "url": "https://feeds.bbci.co.uk/bengali/rss.xml",
  "lang": "bn",
  "cat": "auto",
  "site": "https://www.bbc.com/bengali"
 },
 {
  "name": "প্রথম আলো",
  "url": "https://www.prothomalo.com/feed",
  "lang": "bn",
  "cat": "auto",
  "site": "https://www.prothomalo.com"
 },
 {
  "name": "কালের কণ্ঠ",
  "site": "https://www.kalerkantho.com",
  "urls": [
   "https://www.kalerkantho.com/rss.xml",
   "https://www.kalerkantho.com/feed",
   "https://news.google.com/rss/search?q=site:kalerkantho.com+when:2d&hl=bn&gl=BD&ceid=BD:bn"
  ],
  "lang": "bn",
  "cat": "auto"
 },
 {
  "name": "সমকাল",
  "site": "https://samakal.com",
  "urls": [
   "https://samakal.com/rss.xml",
   "https://samakal.com/feed",
   "https://news.google.com/rss/search?q=site:samakal.com+when:2d&hl=bn&gl=BD&ceid=BD:bn"
  ],
  "lang": "bn",
  "cat": "auto"
 },
 {
  "name": "যুগান্তর",
  "site": "https://www.jugantor.com",
  "urls": [
   "https://www.jugantor.com/feed/rss.xml",
   "https://www.jugantor.com/rss.xml",
   "https://news.google.com/rss/search?q=site:jugantor.com+when:2d&hl=bn&gl=BD&ceid=BD:bn"
  ],
  "lang": "bn",
  "cat": "auto"
 },
 {
  "name": "জাগো নিউজ ২৪",
  "url": "https://www.jagonews24.com/rss/rss.xml",
  "lang": "bn",
  "cat": "auto",
  "site": "https://www.jagonews24.com"
 },
 {
  "name": "বাংলা ট্রিবিউন",
  "url": "https://www.banglatribune.com/feed/",
  "lang": "bn",
  "cat": "auto",
  "site": "https://www.banglatribune.com"
 },
 {
  "name": "রাইজিংবিডি",
  "url": "https://www.risingbd.com/rss/rss.xml",
  "lang": "bn",
  "cat": "auto",
  "site": "https://www.risingbd.com"
 },
 {
  "name": "আজকের পত্রিকা",
  "url": "https://www.ajkerpatrika.com/feed/",
  "lang": "bn",
  "cat": "auto",
  "site": "https://www.ajkerpatrika.com"
 },
 {
  "name": "বিডি২৪লাইভ",
  "url": "https://www.bd24live.com/bangla/feed/",
  "lang": "bn",
  "cat": "auto",
  "site": "https://www.bd24live.com"
 },
 {
  "name": "দৈনিক বাংলাদেশ",
  "url": "https://www.daily-bangladesh.com/rss/rss.xml",
  "lang": "bn",
  "cat": "auto",
  "site": "https://www.daily-bangladesh.com"
 },
 {
  "name": "The Daily Star",
  "url": "https://www.thedailystar.net/frontpage/rss.xml",
  "lang": "en",
  "cat": "national",
  "site": "https://www.thedailystar.net"
 },
 {
  "name": "Dhaka Tribune",
  "url": "https://www.dhakatribune.com/feed",
  "lang": "en",
  "cat": "auto",
  "site": "https://www.dhakatribune.com"
 },
 {
  "name": "The Dhaka Post",
  "url": "https://thedhakapost.com/rss.xml",
  "lang": "en",
  "cat": "auto",
  "site": "https://thedhakapost.com"
 },
 {
  "name": "The Asian Age",
  "url": "https://dailyasianage.com/rss/feed.xml",
  "lang": "en",
  "cat": "auto",
  "site": "https://dailyasianage.com"
 },
 {
  "name": "BBC News",
  "url": "https://feeds.bbci.co.uk/news/world/rss.xml",
  "lang": "en",
  "cat": "world",
  "site": "https://www.bbc.com/news"
 },
 {
  "name": "BBC Sport",
  "url": "https://feeds.bbci.co.uk/sport/rss.xml",
  "lang": "en",
  "cat": "sports",
  "site": "https://www.bbc.com/sport"
 },
 {
  "name": "BBC Business",
  "url": "https://feeds.bbci.co.uk/news/business/rss.xml",
  "lang": "en",
  "cat": "business",
  "site": "https://www.bbc.com/news/business"
 },
 {
  "name": "BBC Technology",
  "url": "https://feeds.bbci.co.uk/news/technology/rss.xml",
  "lang": "en",
  "cat": "tech",
  "site": "https://www.bbc.com/news/technology"
 },
 {
  "name": "BBC Health",
  "url": "https://feeds.bbci.co.uk/news/health/rss.xml",
  "lang": "en",
  "cat": "health",
  "site": "https://www.bbc.com/news/health"
 },
 {
  "name": "BBC Science",
  "url": "https://feeds.bbci.co.uk/news/science_and_environment/rss.xml",
  "lang": "en",
  "cat": "science",
  "site": "https://www.bbc.com/news/science_and_environment"
 },
 {
  "name": "BBC Entertainment",
  "url": "https://feeds.bbci.co.uk/news/entertainment_and_arts/rss.xml",
  "lang": "en",
  "cat": "entertainment",
  "site": "https://www.bbc.com/news/entertainment_and_arts"
 },
 {
  "name": "স্থানীয়: পাবনা ও ঈশ্বরদী",
  "url": "https://news.google.com/rss/search?q=%E0%A6%AA%E0%A6%BE%E0%A6%AC%E0%A6%A8%E0%A6%BE%20OR%20%E0%A6%88%E0%A6%B6%E0%A7%8D%E0%A6%AC%E0%A6%B0%E0%A6%A6%E0%A7%80%20when%3A3d&hl=bn&gl=BD&ceid=BD:bn",
  "site": "",
  "lang": "bn",
  "cat": "national",
  "area": "pabna",
  "publisher_from_title": true
 },
 {
  "name": "স্থানীয়: গাজীপুর",
  "url": "https://news.google.com/rss/search?q=%E0%A6%97%E0%A6%BE%E0%A6%9C%E0%A7%80%E0%A6%AA%E0%A7%81%E0%A6%B0%20OR%20%E0%A6%9C%E0%A6%AF%E0%A6%BC%E0%A6%A6%E0%A7%87%E0%A6%AC%E0%A6%AA%E0%A7%81%E0%A6%B0%20when%3A3d&hl=bn&gl=BD&ceid=BD:bn",
  "site": "",
  "lang": "bn",
  "cat": "national",
  "area": "gazipur",
  "publisher_from_title": true
 }
]'''
FEEDS = json.loads(_feeds.read_text(encoding="utf-8")) if _feeds else json.loads(BUILTIN_FEEDS)
print("Feeds loaded from:", _feeds or "built-in list", "-", len(FEEDS), "feeds")
(ROOT / "data").mkdir(exist_ok=True)
OUT = ROOT / "data" / "news.json"
AREAS = {"pabna": ["পাবনা", "ঈশ্বরদী", "Pabna", "Ishwardi"], "gazipur": ["গাজীপুর", "জয়দেবপুর", "Gazipur"]}
UA = "Mozilla/5.0 (compatible; DailyDhakaNewsBot/1.0)"
MAX_PER_FEED, MAX_TOTAL, MAX_AGE_DAYS = 30, 400, 10
SUMMARY_CHARS = 160        # short excerpt only — readers click through to the publisher for the full story
STORE_IMAGES = True        # stores only the picture ADDRESS (not the file); the reader's browser loads it from the publisher. Set False to turn photos off.

# keyword hints used when a feed does not say which section an item belongs to
CAT_WORDS = [
    ("sports", ["খেলা", "ক্রিকেট", "ফুটবল", "ম্যাচ", "বিপিএল", "টেস্ট", "ওয়ানডে", "টি-টোয়েন্টি", "সাকিব", "মেসি", "রোনালদো", "বিশ্বকাপ", "sport", "cricket", "football", "match", "league", "tournament"]),
    ("business", ["অর্থনীতি", "ব্যবসা", "বাণিজ্য", "শেয়ারবাজার", "ব্যাংক", "টাকা", "ডলার", "রপ্তানি", "আমদানি", "বাজেট", "economy", "business", "bank", "export", "import", "stock", "market", "taka", "budget", "trade"]),
    ("tech", ["প্রযুক্তি", "মোবাইল", "ফোন", "ইন্টারনেট", "এআই", "কৃত্রিম বুদ্ধিমত্তা", "টেক", "সফটওয়্যার", "অ্যাপ", "tech", "software", "internet", "smartphone", "cyber", " ai ", "robot"]),
    ("entertainment", ["বিনোদন", "সিনেমা", "চলচ্চিত্র", "নাটক", "গান", "অভিনেত্রী", "অভিনেতা", "film", "movie", "cinema", "music", "celebrity", "actor", "actress", "drama"]),
    ("health", ["স্বাস্থ্য", "চিকিৎসা", "ডেঙ্গু", "হাসপাতাল", "রোগ", "ভাইরাস", "health", "hospital", "disease", "dengue", "medical", "doctor"]),
    ("science", ["বিজ্ঞান", "মহাকাশ", "জলবায়ু", "গবেষণা", "science", "space", "climate", "research", "nasa"]),
    ("world", ["আন্তর্জাতিক", "যুক্তরাষ্ট্র", "ভারত", "চীন", "রাশিয়া", "ইসরায়েল", "ফিলিস্তিন", "ইউক্রেন", "world", "international", "global", "united nations", "trump", "gaza", "ukraine", "russia", "china", "india"]),
]
SECTION_MAP = {  # RSS <category> values -> our categories
    "sports": "sports", "খেলা": "sports", "business": "business", "economy": "business", "অর্থনীতি": "business", "বাণিজ্য": "business",
    "technology": "tech", "tech": "tech", "প্রযুক্তি": "tech", "entertainment": "entertainment", "বিনোদন": "entertainment",
    "health": "health", "স্বাস্থ্য": "health", "science": "science", "বিজ্ঞান": "science",
    "world": "world", "international": "world", "আন্তর্জাতিক": "world", "বিশ্ব": "world",
    "national": "national", "bangladesh": "national", "জাতীয়": "national", "বাংলাদেশ": "national", "country": "national", "দেশ": "national",
}

def local(tag):
    return tag.rsplit("}", 1)[-1].lower() if isinstance(tag, str) else ""

def clean(s, limit=None):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s*(Details|Read more|বিস্তারিত|আরও পড়ুন)\s*[»>…\.]*\s*$", "", s, flags=re.I)
    if limit and len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0].rstrip(" ,;:-–—") + "…"
    return s

def parse_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = parsedate_to_datetime(s)
    except Exception:
        try:
            d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        except Exception:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)
    return d.astimezone(timezone.utc)

def classify(feed_cat, categories, title, summary):
    if feed_cat and feed_cat != "auto":
        return feed_cat
    for c in categories:
        k = c.strip().lower()
        if k in SECTION_MAP:
            return SECTION_MAP[k]
    text = " " + (title + " " + summary).lower() + " "
    for cat, words in CAT_WORDS:
        if any(w in text for w in words):
            return cat
    return "national"

def parse_feed(data, feed, gnews=False):
    data = data.lstrip(b"\xef\xbb\xbf").lstrip()
    root = ET.fromstring(data)
    entries = [e for e in root.iter() if local(e.tag) in ("item", "entry")]
    out = []
    for e in entries[:MAX_PER_FEED]:
        f = {"cats": []}
        raw_html = ""
        for ch in e:
            t = local(ch.tag)
            if t == "title":
                f["title"] = clean("".join(ch.itertext()))
            elif t == "link":
                f["link"] = (ch.get("href") or (ch.text or "")).strip() if not f.get("link") or ch.get("rel") == "alternate" else f["link"]
            elif t in ("description", "summary", "content", "encoded"):
                txt = "".join(ch.itertext())
                if t in ("description", "summary") or not f.get("desc"):
                    f["desc"] = txt
                raw_html += txt
            elif t in ("pubdate", "published", "updated", "date"):
                f.setdefault("date", ch.text)
            elif t == "source" and (ch.text or "").strip():
                f["pub"] = ch.text.strip()
            elif t == "category":
                f["cats"].append((ch.get("term") or ch.text or "").strip())
            elif t in ("thumbnail", "content") and ch.get("url"):
                if t == "thumbnail" or "image" in (ch.get("type") or "image") or (ch.get("medium") == "image"):
                    f.setdefault("img", ch.get("url"))
            elif t == "enclosure" and "image" in (ch.get("type") or "") and ch.get("url"):
                f.setdefault("img", ch.get("url"))
        if not f.get("title") or not f.get("link"):
            continue
        if not f.get("img"):
            m = re.search(r"<img[^>]+src=[\"']([^\"']+)[\"']", html.unescape(raw_html))
            if m:
                f["img"] = m.group(1)
        d = parse_date(f.get("date")) or datetime.now(timezone.utc)
        summary = clean(f.get("desc", ""), SUMMARY_CHARS)
        title = f["title"]
        if gnews:   # Google News headlines look like "Title - Publisher"; its description is only a link list
            summary = ""
            msuf = re.search(r"\s+[-–—]\s+([^-–—]{2,40})$", title)
            if msuf and not f.get("pub"):
                f["pub"] = msuf.group(1).strip()
            title = re.sub(r"\s+[-–—]\s+[^-–—]{2,40}$", "", title).strip() or title
            f["img"] = ""
        f["title"] = title
        if summary.lower().startswith(f["title"].lower()[:40]):
            summary = ""
        img = (f.get("img") or "") if STORE_IMAGES else ""
        if img.startswith("//"):
            img = "https:" + img
        if not img.startswith("http"):
            img = ""
        out.append({
            "id": hashlib.md5(f["link"].encode()).hexdigest()[:10],
            "title": f["title"], "summary": summary, "link": f["link"], "source": (f.get("pub") if feed.get("publisher_from_title") and f.get("pub") else feed["name"]),
            "area": feed.get("area", ""),
            "lang": feed["lang"], "cat": classify(feed.get("cat"), f["cats"], f["title"], summary),
            "published": d.isoformat(timespec="seconds"), "image": img,
        })
    return out

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml, text/xml, */*"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()

def main():
    items, ok, failed = [], [], []
    for feed in FEEDS:
        got, used = [], None
        urls = list(feed.get("urls") or [feed["url"]])
        host = feed.get("site", "").replace("https://", "").replace("http://", "").strip("/")
        if host and not any("news.google.com" in u for u in urls):      # last resort: Google News for that site
            hl, ceid = ("bn", "BD:bn") if feed.get("lang") == "bn" else ("en", "BD:en")
            urls.append(f"https://news.google.com/rss/search?q=site:{host}+when:2d&hl={hl}&gl=BD&ceid={ceid}")
        for url in urls:       # try each address until one gives items
            try:
                got = parse_feed(fetch(url), feed, gnews="news.google.com" in url)
                if got:
                    used = url
                    break
                print(f'  .. {feed["name"]}: no items at {url}')
            except Exception as ex:
                print(f'  .. {feed["name"]}: {type(ex).__name__} at {url}: {ex}')
        if got:
            items += got
            ok.append(f'{feed["name"]} ({len(got)})')
            print(f'OK   {feed["name"]}: {len(got)} items via {used}')
        else:
            failed.append(feed["name"])
            print(f'FAIL {feed["name"]}: no working address')
    if not items:
        print("No items fetched from any feed — keeping the existing news.json.")
        return 0
    cutoff = datetime.now(timezone.utc) - timedelta(days=MAX_AGE_DAYS)
    seen, seen_t, uniq = set(), set(), []
    for it in sorted(items, key=lambda x: x["published"], reverse=True):
        tk = re.sub(r"\W+", "", it["title"].lower())[:50]
        if it["link"] in seen or tk in seen_t or datetime.fromisoformat(it["published"]) < cutoff:
            continue
        seen.add(it["link"]); seen_t.add(tk)
        for ar, words in AREAS.items():
            if not it.get("area") and any(w in (it["title"] + " " + it["summary"]) for w in words):
                it["area"] = ar
        uniq.append(it)
    local = [i for i in uniq if i.get("area")][:80]
    rest = [i for i in uniq if not i.get("area")]
    uniq = sorted(rest[:MAX_TOTAL - len(local)] + local, key=lambda x: x["published"], reverse=True)
    old = {}
    if OUT.exists():
        try:
            old = json.loads(OUT.read_text(encoding="utf-8"))
        except Exception:
            pass
    if old.get("items") == uniq:
        print("News unchanged — nothing to write.")
        return 0
    used_names = {i["source"] for i in uniq}
    sources = [{"name": f["name"], "site": f.get("site", ""), "lang": f["lang"]} for f in FEEDS if f["name"] in used_names]
    OUT.write_text(json.dumps({"updated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "sources": sources, "sources_ok": ok, "sources_failed": failed, "items": uniq}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Wrote {len(uniq)} items. OK: {len(ok)} feeds, failed: {len(failed)}.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
