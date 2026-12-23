#!/usr/bin/env python3
"""Check the resource lists in README.md against the format in CONTRIBUTING.md.

Usage, from the repo root: python3 .claude/skills/add-ba-resource/scripts/check_format.py [file]
Checks format only. It does not open links or judge quality.
"""
import re
import sys

TODO = "- _To be added_"
LINE = re.compile(r"- (?P<type>📄|🎓|🎥|📚|🛠️?|🌐|🏅)(?P<star> ⭐)?(?P<paid> 💰)? "
                  r"\[(?P<title>[^\]]+)\]\((?P<url>https?://[^\s]+)\) - (?P<desc>\S.*)")
TRACKING = re.compile(r"[?&](utm_\w+|aff\w*|ref|referral\w*|coupon\w*|irclickid|fbclid|gclid|tag)=", re.I)
SHORTENERS = re.compile(r"https?://(www\.)?(bit\.ly|tinyurl\.com|t\.co|goo\.gl|amzn\.to|ow\.ly)/", re.I)


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def check(text):
    problems, seen, lists = [], {}, {}
    section = heading = ""
    slugs = {slug(h) for h in re.findall(r"^#{1,6} (.+)$", text, re.M)}
    for number, line in enumerate(text.splitlines(), 1):
        def report(message):
            problems.append(f"line {number}: {message}\n    {line.strip()}")

        for anchor in re.findall(r"\]\(#([^)]+)\)", line):
            if anchor not in slugs:
                report(f"link to a heading that does not exist: #{anchor}")
        if match := re.match(r"(#{2,6}) (.+)", line):
            heading = match[2]
            if len(match[1]) == 2:
                section = heading
            continue
        if section not in ("Learning Path", "Specializations", "General Resources"):
            continue
        if not re.match(r"\s*[-*+] ", line) or line.startswith(("- **Topics:**", "- **Techniques:**")):
            continue
        items = lists.setdefault(heading, [])
        if line.strip() == TODO:
            items.append("todo")
            if len(items) > 1:
                report('remove "_To be added_" from a list that has resources')
            continue
        if items and items[0] == "todo":
            report('replace "_To be added_" instead of adding below it')
        match = LINE.fullmatch(line.rstrip())
        if not match:
            items.append("item")
            report("expected: - 📄 [Title](https://...) - Author or site. Why it is worth reading.")
            continue
        if match["star"]:
            if "star" in items:
                report("only one ⭐ is allowed per list")
            elif items:
                report("the ⭐ item must come first in its list")
        items.append("star" if match["star"] else "item")
        if not match["desc"].endswith("."):
            report("end the description with a period")
        if TRACKING.search(match["url"]):
            report("remove tracking or affiliate parameters from the link")
        if SHORTENERS.match(match["url"]):
            report("use the full link, not a shortened one")
        key = re.sub(r"^https?://(www\.)?", "", match["url"].split("#")[0]).rstrip("/").lower()
        if key in seen:
            report(f"already listed on line {seen[key]}")
        seen.setdefault(key, number)
    return problems, len(seen)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "README.md"
    with open(path, encoding="utf-8") as file:
        found, total = check(file.read())
    print("\n".join(found + [f"{total} resources checked, {len(found)} problem(s) found."]))
    sys.exit(1 if found else 0)
