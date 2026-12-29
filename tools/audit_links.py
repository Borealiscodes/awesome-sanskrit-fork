#!/usr/bin/env python3
"""Zero-dependency accessibility, link-hygiene, and Devanagari Unicode auditor."""

from __future__ import annotations

import argparse
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

INLINE_CODE_RE = re.compile(r"`[^`]+`")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
BARE_URL_RE = re.compile(r"(?<!\]\()(?<!<)(https?://[^\s)>]+)")
DEVANAGARI_RE = re.compile(r"[\u0900-\u097F]")

# Domains confirmed hijacked, repurposed for spam/gambling, or malicious
BLOCKED_DOMAINS: dict[str, str] = {
    "holybooks.com": "Expired domain taken over by offshore online casino affiliate spam (audited Dec 2026)",
}


def normalize_url(url: str) -> str:
    return url.rstrip("/").lower()


def match_blocked_domain(url: str) -> tuple[str, str] | None:
    """Return (blocked_domain, reason) if URL host matches or is a subdomain of a blocked domain."""
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    for domain, reason in BLOCKED_DOMAINS.items():
        if host == domain or host.endswith(f".{domain}"):
            return domain, reason
    return None


def check_url_live(url: str, timeout: float = 8.0) -> tuple[str, str]:
    """Return ('OK' | 'MANUAL' | 'DEAD', detail_message)."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                code = getattr(resp, "status", 200)
                if 200 <= code < 400:
                    return "OK", f"HTTP {code}"
                return "DEAD", f"HTTP {code}"
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (400, 403, 405, 429):
                continue
            if exc.code in (400, 403, 429):
                return "MANUAL", f"HTTP {exc.code} (bot-protected; verify in browser)"
            return "DEAD", f"HTTP {exc.code}"
        except urllib.error.URLError as exc:
            if isinstance(exc.reason, ssl.SSLCertVerificationError):
                return "MANUAL", f"SSL chain warning ({exc.reason.verify_message}); verify in browser"
            if method == "HEAD":
                continue
            return "DEAD", f"URLError: {exc.reason}"
        except Exception as exc:  # noqa: BLE001
            if method == "HEAD":
                continue
            return "DEAD", f"{type(exc).__name__}: {exc}"
    return "DEAD", "Unreachable"


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit README.md for accessibility and script preservation.")
    parser.add_argument("readme", nargs="?", default="README.md", help="Path to Markdown file (default: README.md)")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero if bare URLs, duplicates, HTTP, blocked domains, or dead links exist",
    )
    parser.add_argument("--check-network", action="store_true", help="Verify live HTTP status of all unique URLs")
    args = parser.parse_args()

    path = Path(args.readme)
    if not path.is_file():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # 1. Devanagari script presence check (U+0900..U+097F)
    devanagari_chars = DEVANAGARI_RE.findall(text)

    # 2. Extract Markdown links vs. bare URLs (ignoring inline `code` examples)
    md_links: list[tuple[int, str, str]] = []
    bare_urls: list[tuple[int, str]] = []
    all_urls: list[str] = []

    for lineno, line in enumerate(lines, start=1):
        no_code = INLINE_CODE_RE.sub("", line)
        for match in MD_LINK_RE.finditer(no_code):
            anchor, url = match.group(1).strip(), match.group(2).strip()
            md_links.append((lineno, anchor, url))
            all_urls.append(url)

        scrubbed = MD_LINK_RE.sub("", no_code)
        for match in BARE_URL_RE.finditer(scrubbed):
            url = match.group(1).strip()
            bare_urls.append((lineno, url))
            all_urls.append(url)

    # 3. Check duplicates, insecure HTTP, and blocked/hijacked domains
    normalized_counts = Counter(normalize_url(u) for u in all_urls)
    duplicates = {u: c for u, c in normalized_counts.items() if c > 1}
    insecure_http = [u for u in dict.fromkeys(all_urls) if u.startswith("http://")]
    blocked_hits: list[tuple[str, str, str]] = []
    for url in dict.fromkeys(all_urls):
        hit = match_blocked_domain(url)
        if hit:
            blocked_hits.append((url, hit[0], hit[1]))

    # 4. Report
    print(f"=== Accessibility & Script Audit: {path} ===")
    print(f"Devanagari characters (U+0900-U+097F): {len(devanagari_chars)}")
    print(f"Descriptive Markdown links:           {len(md_links)}")
    print(f"Bare URLs (screen-reader barrier):    {len(bare_urls)}")
    print(f"Duplicate URLs:                       {len(duplicates)}")
    print(f"Insecure http:// URLs:                {len(insecure_http)}")
    print(f"Blocked/hijacked domains:             {len(blocked_hits)}")

    if not devanagari_chars:
        print("\n[FAIL] No Devanagari Unicode characters found! Possible script attrition.")
        return 1

    if bare_urls:
        print("\n[WARN] Bare URLs (replace with descriptive [Title](URL) links):")
        for lineno, url in bare_urls[:25]:
            print(f"  Line {lineno}: {url}")
        if len(bare_urls) > 25:
            print(f"  ... and {len(bare_urls) - 25} more.")

    if duplicates:
        print("\n[WARN] Duplicate URLs:")
        for url, count in sorted(duplicates.items()):
            print(f"  ({count}x) {url}")

    if insecure_http:
        print("\n[WARN] Insecure http:// URLs (upgrade to https:// or archive):")
        for url in insecure_http:
            print(f"  {url}")

    if blocked_hits:
        print("\n[WARN] Blocked/hijacked domains detected:")
        for url, domain, reason in blocked_hits:
            print(f"  {url} ({domain}: {reason})")

    dead_links: list[tuple[str, str]] = []
    manual_links: list[tuple[str, str]] = []
    if args.check_network:
        unique_urls = list(dict.fromkeys(all_urls))
        print(f"\nChecking live reachability for {len(unique_urls)} unique URLs...")
        for url in unique_urls:
            status, detail = check_url_live(url)
            if status == "DEAD":
                dead_links.append((url, detail))
                print(f"  [DEAD]         {url} -> {detail}")
            elif status == "MANUAL":
                manual_links.append((url, detail))
                print(f"  [MANUAL CHECK] {url} -> {detail}")

    if args.strict and (bare_urls or duplicates or insecure_http or blocked_hits or dead_links):
        print("\n[FAIL] Strict accessibility gate failed.")
        return 1

    print("\n[OK] Audit completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
