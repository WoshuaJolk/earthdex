"""Rules about hidden places. The shared policy calls `policy_errors` for every pull request."""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))  # PYTHONSAFEPATH leaves this out
import location_guard as guard  # noqa: E402


def finding_location(text: str) -> str:
    parts = text.split("---", 2)
    try:
        meta = yaml.safe_load(parts[1]) if len(parts) == 3 else None
    except yaml.YAMLError:
        meta = None
    return str(meta.get("location") or "").strip().lower() if isinstance(meta, dict) else ""


def page_location(change, slug: str) -> str:
    page = change.page(slug)
    return finding_location(page.read_text(encoding="utf-8", errors="replace")) if page.is_file() else ""


def policy_errors(change) -> list[str]:
    errors = []
    if not change.is_maintainer:
        for slug in change.existing_slugs:
            before = finding_location(change.git("show", f"{change.base_ref}:findings/{slug}.md"))
            if before != "public" and page_location(change, slug) == "public":
                errors.append(f"Only maintainers may change `{slug}` to `location: public`.")

    places = [page_location(change, slug) for slug in change.slugs]
    if any(place != "public" for place in places):
        messages = change.git("log", "--format=%B", f"{change.base_ref}..HEAD")
        kinds = {kind for _, kind in guard.scan_text(messages, prose=True, place=True)}
        errors += [f"A commit message looks like it contains {kind}. Open a new pull request without it." for kind in sorted(kinds)]
    return errors
