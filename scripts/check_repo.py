#!/usr/bin/env python3
"""Check public content, local links, PNG integrity and privacy without network access."""
import argparse
import ipaddress
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import zlib

ROOT = Path(__file__).resolve().parents[1]
ISSUES = []
PATTERNS = {
    "email": r"(?i)[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)+",
    "absolute-local-path": r"(?i)(?:\b[a-z]:[\\/]|/(?:Users|home)/[^\s/]+|\\\\[a-z0-9_-]+\\)",
    "session-identifier": r"(?i)\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b|\b(?:todo|sess|session|thread)_[a-z0-9]{12,}\b",
    "secret-prefix": r"\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[A-Za-z0-9_-]{25,}|AKIA[A-Z0-9]{16})\b",
    "private-key": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    "jwt": r"\beyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\b",
    "secret-assignment": r"(?i)(?:api[_-]?key|access[_-]?token|password|authorization)\s*[:=]\s*[\"']?[a-z0-9_+/=-]{20,}",
}


def issue(location, kind):
    # Matched private values are intentionally never printed.
    ISSUES.append({"location": location, "kind": kind})


def scan_text(text, location, deny_terms):
    for kind, pattern in PATTERNS.items():
        for match in re.finditer(pattern, text):
            line = text.count("\n", 0, match.start()) + 1
            issue(f"{location}:{line}", kind)
    for match in re.finditer(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])", text):
        try:
            ipaddress.ip_address(match.group())
            issue(location, "ip-address")
        except ValueError:
            pass
    for candidate in re.findall(r"(?<![\w:])(?:[0-9a-fA-F]{0,4}:){2,}[0-9a-fA-F]{0,4}(?![\w:])", text):
        try:
            ipaddress.IPv6Address(candidate)
            issue(location, "ip-address")
        except ValueError:
            pass
    lowered = text.casefold()
    for term in deny_terms:
        if term and term.casefold() in lowered:
            issue(location, "private-deny-term")


def check_png(data, location, deny_terms):
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        issue(location, "invalid-png-signature")
        return {}
    offset, chunks, dimensions = 8, [], None
    while offset + 12 <= len(data):
        size = struct.unpack(">I", data[offset:offset + 4])[0]
        kind = data[offset + 4:offset + 8]
        end = offset + 12 + size
        if end > len(data):
            issue(location, "truncated-png")
            break
        payload = data[offset + 8:offset + 8 + size]
        expected = struct.unpack(">I", data[end - 4:end])[0]
        if zlib.crc32(kind + payload) & 0xffffffff != expected:
            issue(location, "png-crc")
        chunks.append(kind.decode("ascii", errors="replace"))
        if kind == b"IHDR":
            dimensions = list(struct.unpack(">II", payload[:8]))
        if kind in (b"tEXt", b"zTXt", b"iTXt", b"eXIf", b"caBX"):
            # Fail closed for textual/EXIF/provenance metadata requiring inspection.
            scan_text(payload.decode("utf-8", errors="ignore"), location + ":metadata", deny_terms)
            issue(location, "png-metadata-needs-review")
        offset = end
        if kind == b"IEND":
            break
    if not chunks or chunks[-1] != "IEND" or offset != len(data):
        issue(location, "png-trailing-or-missing-data")
    return {"dimensions": dimensions, "chunks": sorted(set(chunks)), "bytes": len(data)}


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.PIPE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--history", action="store_true", help="Also inspect all reachable Git objects, reflogs and local config")
    parser.add_argument("--deny-file", type=Path, help="External JSON list of private names, hostnames and domains")
    args = parser.parse_args()
    deny_terms = []
    if args.deny_file:
        if args.deny_file.resolve().is_relative_to(ROOT):
            parser.error("Keep the private deny list outside the repository")
        deny_terms = json.loads(args.deny_file.read_text(encoding="utf-8-sig"))
        if not isinstance(deny_terms, list) or not all(isinstance(t, str) for t in deny_terms):
            parser.error("Deny list must be a JSON array of strings")

    files = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.relative_to(ROOT).parts]
    images, markdown, local_links, mermaid = {}, {}, 0, 0
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        scan_text(rel, "filename", deny_terms)
        data = path.read_bytes()
        if path.suffix == ".png":
            images[rel] = check_png(data, rel, deny_terms)
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            issue(rel, "unexpected-binary-file")
            continue
        scan_text(text, rel, deny_terms)
        if path.suffix == ".md":
            markdown[rel] = text
            mermaid += len(re.findall(r"^```mermaid\s*$", text, re.M))
            if len(re.findall(r"^```", text, re.M)) % 2:
                issue(rel, "unclosed-code-fence")
            for target in re.findall(r"!?\[[^\]]*\]\(([^)\s]+)\)", text):
                parsed = urlsplit(target)
                if parsed.scheme or not parsed.path:
                    continue
                local_links += 1
                resolved = (path.parent / unquote(parsed.path)).resolve()
                if not resolved.is_relative_to(ROOT) or not resolved.exists():
                    issue(rel, "broken-local-link")

    required = ["README.md", "LICENSE", "assets/README.md", "docs/00-origin.md",
                "docs/01-architecture.md", "docs/02-model-routing.md", "docs/03-workflow.md",
                "docs/04-intent-shortcut.md", "docs/05-operations.md", "docs/06-pitfalls.md",
                "docs/07-sources.md", "docs/08-publication.md", "docs/09-validation.md",
                "templates/task.md", "templates/advisory.md", "templates/fact-pack.md",
                "templates/receipt.md", "templates/profiles.json", "scripts/launch-worker.ps1"]
    for rel in required:
        if not (ROOT / rel).is_file():
            issue(rel, "missing-required-file")
    readme = markdown.get("README.md", "")
    embeds = re.findall(r"!\[[^\]]*\]\((assets/[^)]+\.png)\)", readme)
    if not 3 <= len(images) <= 5 or set(embeds) != set(images):
        issue("README.md", "image-count-or-embedding")
    if mermaid < 2:
        issue("README.md", "missing-mermaid-diagrams")
    try:
        profiles = json.loads((ROOT / "templates/profiles.json").read_text(encoding="utf-8"))
        if len(profiles) != 5 or any(not all(p.get(k) for k in ("model", "effort", "tier", "role")) for p in profiles.values()):
            issue("templates/profiles.json", "incomplete-explicit-profile")
    except (ValueError, OSError):
        issue("templates/profiles.json", "invalid-profile-json")

    history_count = 0
    if args.history:
        try:
            objects = git("rev-list", "--objects", "--all").decode().splitlines()
            for entry in objects:
                oid, _, name = entry.partition(" ")
                kind = git("cat-file", "-t", oid).decode().strip()
                if kind in ("commit", "tag", "blob"):
                    data = git("cat-file", kind, oid)
                    location = "git-object/" + (name or kind)
                    if data.startswith(b"\x89PNG"):
                        check_png(data, location, deny_terms)
                    else:
                        scan_text(data.decode("utf-8", errors="replace"), location, deny_terms)
                    history_count += 1
            scan_text(git("config", "--local", "--list").decode(), "git-local-config", deny_terms)
            scan_text(git("reflog", "--all", "--format=%gn <%ge> %gs").decode(), "git-reflog", deny_terms)
            scan_text(git("for-each-ref", "--format=%(refname)").decode(), "git-refs", deny_terms)
        except subprocess.CalledProcessError:
            issue("git", "history-check-failed")

    report = {"status": "PASS" if not ISSUES else "FAIL", "files": len(files),
              "markdown_files": len(markdown), "local_links": local_links,
              "mermaid_blocks": mermaid, "images": images,
              "private_deny_terms": len(deny_terms), "git_objects_scanned": history_count,
              "issues": ISSUES,
              "scope": "text, filenames, PNG structure/metadata, optional Git history; visible image privacy requires visual review"}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if ISSUES else 0


if __name__ == "__main__":
    sys.exit(main())
