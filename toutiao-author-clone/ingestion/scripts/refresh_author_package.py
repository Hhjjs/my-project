#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import pathlib
import shutil
import subprocess
import sys
from datetime import datetime, timezone


ROOT = pathlib.Path(__file__).resolve().parents[3]
PACKAGE_DIR = ROOT / "toutiao-author-clone"
INGESTION_DIR = PACKAGE_DIR / "ingestion"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Refresh the author-clone package from ingestion outputs.")
    parser.add_argument("--author-slug", required=True, help="author slug, for example piaodangwugenshu")
    parser.add_argument("--author-name", default="Piaodang Wugenshu", help="display name for the generated manifest")
    parser.add_argument("--url-list", type=pathlib.Path, default=None)
    parser.add_argument("--file-list", type=pathlib.Path, default=None)
    parser.add_argument(
        "--derived-output-dir",
        type=pathlib.Path,
        default=None,
        help="optional override for the ingestion derived output directory",
    )
    parser.add_argument(
        "--skip-build",
        action="store_true",
        help="skip the build step and only sync the existing derived outputs",
    )
    return parser.parse_args()


def ensure_exists(path: pathlib.Path, label: str) -> None:
    if not path.exists():
        raise FileNotFoundError(f"{label} not found: {path}")


def run_build(args: argparse.Namespace, derived_output_dir: pathlib.Path) -> None:
    command = [
        sys.executable,
        str(INGESTION_DIR / "scripts" / "build_author_clone_assets.py"),
        "--output-dir",
        str(derived_output_dir),
    ]
    if args.url_list:
        command.extend(["--url-list", str(args.url_list)])
    if args.file_list:
        command.extend(["--file-list", str(args.file_list)])
    subprocess.run(command, check=True, cwd=str(ROOT))


def sync_file(source: pathlib.Path, target: pathlib.Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def build_manifest(author_slug: str, author_name: str, derived_dir: pathlib.Path) -> dict:
    return {
        "author_slug": author_slug,
        "author_name": author_name,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "derived_output_dir": str(derived_dir.relative_to(ROOT).as_posix()),
        "rules_generated_dir": f"toutiao-author-clone/rules/generated/{author_slug}",
        "prompts_generated_dir": f"toutiao-author-clone/prompts/generated/{author_slug}",
        "artifacts": {
            "author_profile": "author_profile.generated.md",
            "style_pack": "style_pack.generated.md",
            "topic_pool": "topic_pool.generated.csv",
            "style_pool": "style_pool.generated.csv",
            "banned_phrases": "banned_phrases.generated.txt",
            "high_frequency_phrases": "high_frequency_phrases.generated.txt",
            "prompt_inputs": "prompt_inputs.generated.json",
            "article_index": "article_index.csv",
            "article_records": "article_records.jsonl",
            "dedupe_report": "dedupe_report.json",
        },
    }


def main() -> int:
    args = parse_args()
    derived_dir = args.derived_output_dir or (INGESTION_DIR / "examples" / args.author_slug)
    if not args.skip_build:
        run_build(args, derived_dir)

    ensure_exists(derived_dir, "derived output directory")

    rules_generated_dir = PACKAGE_DIR / "rules" / "generated" / args.author_slug
    prompts_generated_dir = PACKAGE_DIR / "prompts" / "generated" / args.author_slug
    docs_generated_dir = PACKAGE_DIR / "docs" / "generated"

    file_map = {
        "author_profile.generated.md": rules_generated_dir / "author_profile.generated.md",
        "style_pack.generated.md": rules_generated_dir / "style_pack.generated.md",
        "topic_pool.generated.csv": rules_generated_dir / "topic_pool.generated.csv",
        "style_pool.generated.csv": rules_generated_dir / "style_pool.generated.csv",
        "banned_phrases.generated.txt": rules_generated_dir / "banned_phrases.generated.txt",
        "high_frequency_phrases.generated.txt": rules_generated_dir / "high_frequency_phrases.generated.txt",
        "prompt_inputs.generated.json": prompts_generated_dir / "prompt_inputs.generated.json",
        "article_index.csv": docs_generated_dir / f"{args.author_slug}.article_index.csv",
        "dedupe_report.json": docs_generated_dir / f"{args.author_slug}.dedupe_report.json",
    }

    for source_name, target_path in file_map.items():
        source_path = derived_dir / source_name
        ensure_exists(source_path, source_name)
        sync_file(source_path, target_path)

    manifest = build_manifest(args.author_slug, args.author_name, derived_dir)
    manifest_path = docs_generated_dir / f"{args.author_slug}.author_package_manifest.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"author_slug={args.author_slug}")
    print(f"derived_output_dir={derived_dir.relative_to(ROOT).as_posix()}")
    print(f"rules_generated_dir={rules_generated_dir.relative_to(ROOT).as_posix()}")
    print(f"prompts_generated_dir={prompts_generated_dir.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
