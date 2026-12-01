"""Build coil-releases/CHANGELOG.md from notes/v*.md: each release's "What's new" bullets.

usage: py -3 tools/make_changelog.py   (rewrites CHANGELOG.md; run it after adding notes/vX.Y.Z.md)
"""
import datetime
import os
import re
import subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO)


def version_key(name):
    return tuple(int(x) for x in name[1:-3].split("."))


def added(path):
    out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ad", "--date=short", "--", path],
                         capture_output=True, text=True).stdout.split()
    # Notes not committed yet: the release being made today.
    return out[-1] if out else datetime.date.today().isoformat()


parts = [
    "# Changelog\n",
    "What changed in each release of Coil, newest first. Each release's page has its downloads "
    "and their SHA-256: [releases](https://github.com/bluscape/coil-releases/releases).\n",
]
for name in sorted((n for n in os.listdir("notes") if re.fullmatch(r"v[\d.]+\.md", n)), key=version_key, reverse=True):
    text = open(os.path.join("notes", name), encoding="utf8").read().replace("\r\n", "\n")
    v = name[1:-3]
    parts.append(f"## [{v}](https://github.com/bluscape/coil-releases/releases/tag/v{v}) ({added('notes/' + name)})\n")
    m = re.search(r"^## What's new\n+(.*?)(?=^## |\Z)", text, re.S | re.M)
    if m:
        parts.append(m.group(1).strip() + "\n")
    else:
        # The first release has no "What's new": its opening paragraph says what it is.
        parts.append("- " + text.split("\n\n", 1)[0].strip() + "\n")
open("CHANGELOG.md", "w", encoding="utf8", newline="\n").write("\n".join(parts))
print("CHANGELOG.md:", len(parts) // 2 - 1, "releases")
