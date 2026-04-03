#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass
from html import unescape
from html.parser import HTMLParser
from typing import Iterable


ROOT = pathlib.Path(__file__).resolve().parents[3]
PACKAGE_DIR = ROOT / "toutiao-author-clone"
INGESTION_DIR = PACKAGE_DIR / "ingestion"

BANNED_CANDIDATES = [
    "值得注意的是",
    "不难发现",
    "在某种程度上",
    "随着",
    "综上所述",
    "从某种意义上说",
    "在当下语境下",
    "赋能",
    "闭环",
    "矩阵",
    "降本增效",
    "引发广泛关注",
    "具有重要意义",
]

NOISE_PATTERNS = [
    r"\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}.*",
    r"作品声明[:：].*",
    r"个人观点.*",
    r"仅供参考.*",
]

NOISE_PHRASES = {
    "漂荡无根",
    "荡无根树",
    "作品声明",
    "个人观点",
    "仅供参考",
}

TOPIC_KEYWORDS = {
    "geopolitics": ["美国", "伊朗", "中东", "稀土", "芯片", "能源", "战争", "制裁", "供应链"],
    "property": ["楼市", "房价", "二手房", "新房", "地产", "万科", "房地产"],
    "company-industry": ["营收", "亏损", "库存", "公司", "行业", "华为", "壁仞", "美光"],
    "livelihood-price": ["猪价", "价格", "消费", "贷款", "就业", "民生"],
}


class SimpleHTMLTextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._skip = False
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in {"script", "style", "noscript"}:
            self._skip = True
        if tag in {"p", "div", "br", "article", "section", "li", "h1", "h2", "h3"}:
            self._chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style", "noscript"}:
            self._skip = False
        if tag in {"p", "div", "br", "article", "section", "li", "h1", "h2", "h3"}:
            self._chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if not self._skip:
            self._chunks.append(data)

    def text(self) -> str:
        return "".join(self._chunks)


@dataclass
class SourceArticle:
    source_type: str
    source_ref: str
    title: str
    body: str
    published_at: str | None = None
    author_hint: str | None = None


def read_lines(path: pathlib.Path) -> list[str]:
    if not path.exists():
        return []
    return [line.strip().lstrip("\ufeff") for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def slugify(text: str) -> str:
    text = re.sub(r"[^a-zA-Z0-9_-]+", "-", text.lower()).strip("-")
    return text or "record"


def normalize_space(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def clean_markdown(text: str) -> str:
    text = re.sub(r"^---.*?---\s*", "", text, flags=re.S)
    text = re.sub(r"`{1,3}.*?`{1,3}", "", text, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    text = re.sub(r"\[[^\]]+\]\(([^)]+)\)", r"\1", text)
    text = re.sub(r"^[>#\-*]+\s*", "", text, flags=re.M)
    text = normalize_space(text)
    return strip_noise_lines(text)


def extract_title_and_body_from_markdown(text: str, fallback_name: str) -> tuple[str, str]:
    lines = [line.strip() for line in text.splitlines()]
    title = ""
    for line in lines:
        if not line:
            continue
        title = line.lstrip("#").strip()
        break
    body = clean_markdown(text)
    if title and body.startswith(title):
        body = body[len(title):].strip()
    return title or fallback_name, body


def extract_text_from_html(text: str) -> tuple[str, str]:
    title_match = re.search(r"<title>(.*?)</title>", text, flags=re.I | re.S)
    title = unescape(title_match.group(1)).strip() if title_match else ""
    parser = SimpleHTMLTextExtractor()
    parser.feed(text)
    body = strip_noise_lines(normalize_space(unescape(parser.text())))
    if title and body.startswith(title):
        body = body[len(title):].strip()
    return title or "untitled", body


def strip_noise_lines(text: str) -> str:
    lines = []
    for line in text.splitlines():
        current = line.strip()
        if not current:
            lines.append("")
            continue
        if any(re.fullmatch(pattern, current) for pattern in NOISE_PATTERNS):
            continue
        lines.append(current)
    return normalize_space("\n".join(lines))


def fetch_url(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; AuthorCloneBot/1.0)",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def read_source_from_file(path: pathlib.Path, source_ref: str | None = None) -> SourceArticle:
    raw = path.read_text(encoding="utf-8", errors="replace")
    suffix = path.suffix.lower()
    if suffix in {".html", ".htm"}:
        title, body = extract_text_from_html(raw)
    else:
        title, body = extract_title_and_body_from_markdown(raw, path.stem)
    return SourceArticle(source_type="file", source_ref=source_ref or path.name, title=title, body=body)


def read_source_from_url(url: str) -> SourceArticle:
    raw = fetch_url(url)
    parsed = urllib.parse.urlparse(url)
    fallback_name = pathlib.Path(parsed.path).stem or parsed.netloc
    if "<html" in raw.lower():
        title, body = extract_text_from_html(raw)
    else:
        title, body = extract_title_and_body_from_markdown(raw, fallback_name)
    return SourceArticle(source_type="url", source_ref=url, title=title, body=body)


def body_signature(text: str) -> str:
    normalized = re.sub(r"\s+", "", text)
    tokens = [normalized[i:i + 8] for i in range(0, max(0, len(normalized) - 7), 32)]
    return "|".join(tokens[:24])


def title_formula(title: str) -> str:
    if "不是" in title and "而是" in title:
        return "not-A-but-B"
    if "?" in title or "？" in title:
        return "question-hook"
    if re.search(r"\d", title):
        return "number-plus-judgment"
    if any(mark in title for mark in ["背后", "真相", "真正", "错看"]):
        return "surface-vs-real"
    return "direct-judgment"


def split_paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n{1,2}", text) if p.strip()]


def top_ngrams(texts: Iterable[str], n: int = 4, limit: int = 50) -> list[tuple[str, int]]:
    counter: Counter[str] = Counter()
    for text in texts:
        normalized = re.sub(r"\s+", "", text)
        for i in range(0, max(0, len(normalized) - n + 1)):
            gram = normalized[i:i + n]
            if re.search(r"[，。！？；、“”‘’（）()\-—:：,!?;]", gram):
                continue
            if re.search(r"\d", gram):
                continue
            if any(noise in gram for noise in NOISE_PHRASES):
                continue
            counter[gram] += 1
    return counter.most_common(limit)


def classify_topic(title: str, body: str) -> str:
    joined = f"{title} {body[:500]}"
    scores = {}
    for family, keywords in TOPIC_KEYWORDS.items():
        scores[family] = sum(1 for kw in keywords if kw in joined)
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "general-judgment"


def infer_opening_formula(opening: str) -> str:
    has_number = bool(re.search(r"\d", opening))
    if "不是" in opening and "而是" in opening:
        return "fact-nail-plus-reversal"
    if has_number:
        return "hard-number-first"
    if any(token in opening for token in ["很多人", "多数人", "市场以为", "你以为"]):
        return "public-misread-first"
    return "direct-judgment-first"


def infer_ending_formula(ending: str) -> str:
    if any(token in ending for token in ["不是", "而是"]):
        return "verdict-reversal"
    if any(token in ending for token in ["说明", "意味着", "问题在于"]):
        return "structural-verdict"
    return "open-verdict"


def dedupe_articles(articles: list[SourceArticle]) -> tuple[list[SourceArticle], dict[str, list[str]]]:
    kept: list[SourceArticle] = []
    groups: dict[str, list[str]] = defaultdict(list)
    seen_title = {}
    seen_body = {}
    for article in articles:
        t_hash = hashlib.sha1(article.title.strip().lower().encode("utf-8")).hexdigest()
        b_hash = hashlib.sha1(re.sub(r"\s+", "", article.body).encode("utf-8")).hexdigest()
        group_id = None
        if t_hash in seen_title:
            group_id = seen_title[t_hash]
        elif b_hash in seen_body:
            group_id = seen_body[b_hash]
        if group_id is None:
            group_id = f"group-{len(groups) + 1:03d}"
            seen_title[t_hash] = group_id
            seen_body[b_hash] = group_id
            kept.append(article)
        groups[group_id].append(article.source_ref)
    return kept, groups


def build_records(articles: list[SourceArticle]) -> list[dict]:
    records = []
    phrase_candidates = [phrase for phrase, count in top_ngrams((a.body for a in articles), n=4, limit=120) if count >= 3]
    for idx, article in enumerate(articles, start=1):
        paragraphs = split_paragraphs(article.body)
        opening = paragraphs[0] if paragraphs else ""
        ending = paragraphs[-1] if paragraphs else ""
        phrases = [phrase for phrase in phrase_candidates if phrase in article.body][:12]
        records.append(
            {
                "article_id": f"A{idx:03d}",
                "source_type": article.source_type,
                "source_ref": article.source_ref,
                "title": article.title,
                "published_at": article.published_at,
                "author_hint": article.author_hint,
                "body_chars": len(article.body),
                "paragraph_count": len(paragraphs),
                "opening_excerpt": opening[:160],
                "ending_excerpt": ending[:160],
                "headline_signals": [title_formula(article.title)],
                "topic_signals": [classify_topic(article.title, article.body)],
                "high_frequency_phrases": phrases,
                "fingerprints": {
                    "title_sha1": hashlib.sha1(article.title.encode("utf-8")).hexdigest(),
                    "body_sha1": hashlib.sha1(article.body.encode("utf-8")).hexdigest(),
                    "body_signature": body_signature(article.body),
                },
            }
        )
    return records


def generate_author_profile(records: list[dict], author_name: str) -> str:
    topic_counts = Counter(r["topic_signals"][0] for r in records)
    headline_counts = Counter(sig for r in records for sig in r["headline_signals"])
    opening_counts = Counter(infer_opening_formula(r["opening_excerpt"]) for r in records)
    ending_counts = Counter(infer_ending_formula(r["ending_excerpt"]) for r in records)
    lines = [
        f"# {author_name} Author Profile (Generated)",
        "",
        "## Topic preference summary",
        "",
    ]
    for item, count in topic_counts.most_common():
        lines.append(f"- {item}: {count}")
    lines.extend(
        [
            "",
            "## Headline mechanisms",
            "",
        ]
    )
    for item, count in headline_counts.most_common():
        lines.append(f"- {item}: {count}")
    lines.extend(["", "## Opening formulas", ""])
    for item, count in opening_counts.most_common():
        lines.append(f"- {item}: {count}")
    lines.extend(["", "## Ending formulas", ""])
    for item, count in ending_counts.most_common():
        lines.append(f"- {item}: {count}")
    return "\n".join(lines) + "\n"


def generate_style_pack(records: list[dict], author_name: str) -> str:
    opening_counts = Counter(infer_opening_formula(r["opening_excerpt"]) for r in records)
    ending_counts = Counter(infer_ending_formula(r["ending_excerpt"]) for r in records)
    lines = [
        f"# {author_name} Style Pack (Generated)",
        "",
        "## Derived writing rules",
        "",
        "1. Keep the first paragraph under pressure: fact nail, contradiction, or judgment.",
        "2. Name the public misread early when the topic supports it.",
        "3. Move from event to structure with a visible bridge sentence.",
        "4. Keep paragraphs short enough for mobile reading.",
        "5. End with a verdict, not a recap.",
        "",
        "## Most common opening formulas",
        "",
    ]
    for item, count in opening_counts.most_common(4):
        lines.append(f"- {item}: {count}")
    lines.extend(["", "## Most common ending formulas", ""])
    for item, count in ending_counts.most_common(4):
        lines.append(f"- {item}: {count}")
    return "\n".join(lines) + "\n"


def write_csv(path: pathlib.Path, rows: list[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_jsonl(path: pathlib.Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def create_output_rows(records: list[dict]) -> tuple[list[dict], list[dict], list[str], list[str], dict]:
    topic_rows = []
    style_rows = []
    phrase_counter = Counter()
    for record in records:
        topic_rows.append(
            {
                "sample_id": record["article_id"],
                "reference_title": record["title"],
                "topic_family": record["topic_signals"][0],
                "headline_formula": ",".join(record["headline_signals"]),
                "opening_formula": infer_opening_formula(record["opening_excerpt"]),
                "why_selected": "generated from retained article index",
                "status": "generated",
            }
        )
        style_rows.append(
            {
                "sample_id": record["article_id"],
                "reference_title": record["title"],
                "style_signal": infer_opening_formula(record["opening_excerpt"]),
                "ending_signal": infer_ending_formula(record["ending_excerpt"]),
                "opening_excerpt": record["opening_excerpt"],
                "ending_excerpt": record["ending_excerpt"],
                "status": "generated",
            }
        )
        phrase_counter.update(record["high_frequency_phrases"])
    banned = [phrase for phrase in BANNED_CANDIDATES if any(phrase in r["opening_excerpt"] or phrase in r["ending_excerpt"] for r in records)]
    if not banned:
        banned = BANNED_CANDIDATES[:10]
    frequent = [phrase for phrase, count in phrase_counter.most_common(40) if len(phrase) >= 4]
    prompt_inputs = {
        "author_name": "Piaodang Wugenshu",
        "topic_rules": sorted({row["topic_family"] for row in topic_rows}),
        "style_rules": [
            "open with pressure",
            "correct a public misread early",
            "bridge from event to structure",
            "keep paragraphs short",
            "end with a verdict",
        ],
        "banned_phrases": banned,
        "high_frequency_phrases": frequent[:20],
        "headline_formulas": sorted({row["headline_formula"] for row in topic_rows}),
        "opening_formulas": sorted({row["opening_formula"] for row in topic_rows}),
        "progression_patterns": ["fact -> misread -> reversal -> structure -> verdict"],
        "ending_formulas": sorted({row["ending_signal"] for row in style_rows}),
    }
    return topic_rows, style_rows, banned, frequent, prompt_inputs


def save_outputs(output_dir: pathlib.Path, records: list[dict], dedupe_groups: dict[str, list[str]]) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    index_rows = []
    for record in records:
        index_rows.append(
            {
                "article_id": record["article_id"],
                "source_type": record["source_type"],
                "source_ref": record["source_ref"],
                "title": record["title"],
                "published_at": record["published_at"] or "",
                "author_hint": record["author_hint"] or "",
                "body_chars": record["body_chars"],
                "paragraph_count": record["paragraph_count"],
                "dedupe_group": record["fingerprints"]["title_sha1"][:12],
                "kept": "true",
            }
        )
    write_csv(
        output_dir / "article_index.csv",
        index_rows,
        ["article_id", "source_type", "source_ref", "title", "published_at", "author_hint", "body_chars", "paragraph_count", "dedupe_group", "kept"],
    )
    write_jsonl(output_dir / "article_records.jsonl", records)
    (output_dir / "dedupe_report.json").write_text(json.dumps(dedupe_groups, ensure_ascii=False, indent=2), encoding="utf-8")
    author_name = "Piaodang Wugenshu"
    (output_dir / "author_profile.generated.md").write_text(generate_author_profile(records, author_name), encoding="utf-8")
    (output_dir / "style_pack.generated.md").write_text(generate_style_pack(records, author_name), encoding="utf-8")
    topic_rows, style_rows, banned, frequent, prompt_inputs = create_output_rows(records)
    write_csv(
        output_dir / "topic_pool.generated.csv",
        topic_rows,
        ["sample_id", "reference_title", "topic_family", "headline_formula", "opening_formula", "why_selected", "status"],
    )
    write_csv(
        output_dir / "style_pool.generated.csv",
        style_rows,
        ["sample_id", "reference_title", "style_signal", "ending_signal", "opening_excerpt", "ending_excerpt", "status"],
    )
    (output_dir / "banned_phrases.generated.txt").write_text("\n".join(banned) + ("\n" if banned else ""), encoding="utf-8")
    (output_dir / "high_frequency_phrases.generated.txt").write_text("\n".join(frequent[:40]) + ("\n" if frequent else ""), encoding="utf-8")
    (output_dir / "prompt_inputs.generated.json").write_text(json.dumps(prompt_inputs, ensure_ascii=False, indent=2), encoding="utf-8")


def load_articles(url_list: list[str], file_list: list[str]) -> list[SourceArticle]:
    articles: list[SourceArticle] = []
    for url in url_list:
        articles.append(read_source_from_url(url))
    for file_item in file_list:
        path = pathlib.Path(file_item)
        source_ref = file_item.replace("\\", "/")
        if not path.is_absolute():
            path = ROOT / file_item
        articles.append(read_source_from_file(path, source_ref=source_ref))
    return articles


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build Git-safe author-clone assets from article sources.")
    parser.add_argument("--url-list", type=pathlib.Path, help="newline-separated URL list", default=None)
    parser.add_argument("--file-list", type=pathlib.Path, help="newline-separated local file list", default=None)
    parser.add_argument("--output-dir", type=pathlib.Path, required=True, help="directory for Git-safe derived outputs")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    url_list = read_lines(args.url_list) if args.url_list else []
    file_list = read_lines(args.file_list) if args.file_list else []
    if not url_list and not file_list:
        print("No sources provided. Use --url-list or --file-list.", file=sys.stderr)
        return 1
    articles = load_articles(url_list, file_list)
    retained, groups = dedupe_articles(articles)
    records = build_records(retained)
    save_outputs(args.output_dir, records, groups)
    print(f"retained_articles={len(retained)}")
    print(f"output_dir={args.output_dir.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
