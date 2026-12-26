#!/usr/bin/env python3
"""Lint a Facebook caption or post text.

Checks the first line hook, search terms as plain language, hashtag
and mention load, links, asks, wall-of-text paragraphs, engagement
bait phrasing, optional video section timestamps, and placeholders.
These are this pack's writing rules, not platform rules.

Usage:
    python3 tools/caption_linter.py caption.txt
    python3 tools/caption_linter.py caption.txt --keywords "contract clause"
    python3 tools/caption_linter.py caption.txt --json

Exit code: 0 only when the verdict is READY, 1 otherwise, 2 on no input.
"""
import argparse
import json
import re
import sys

ASKS = {
    "follow": r"\bfollow\b",
    "comment": r"\bcomment\b",
    "share": r"\bshare\b",
    "join": r"\bjoin\b",
    "message": r"\bmessage (?:me|us)\b",
    "buy/shop": r"\b(?:buy|shop|order|get yours)\b",
    "link in comments": r"\blink (?:below|in the comments?)\b",
    "tag": r"\btag\b",
}
BAIT = (r"\btag (?:a friend|someone) (?:to win|for a chance)\b",
        r"\blike and share to win\b",
        r"\bshare (?:this )?or (?:bad luck|you don'?t care)\b",
        r"\bcomment (?:yes|amen) if\b")
TIMESTAMP = re.compile(r"^\s*(\d{1,2}):([0-5]\d)(?::([0-5]\d))?\b")


def check(name, status, detail, fix=""):
    return {"name": name, "status": status, "detail": detail, "fix": fix}


def lint(text, keywords):
    checks = []
    lines = [ln.rstrip() for ln in text.strip().splitlines()]
    body = "\n".join(lines)
    lower = body.lower()
    first = lines[0] if lines else ""

    if "{{" in body:
        checks.append(check("placeholder", "FAIL",
                            "an unfilled {{placeholder}} is still in the text",
                            "Ask for the real value, or cut the sentence."))
    else:
        checks.append(check("placeholder", "PASS", "no placeholders"))

    if len(first) < 20:
        checks.append(check("first_line", "WARN",
                            "first line is %d characters" % len(first),
                            "The first line carries the promise before "
                            "the fold, as a sentence."))
    elif len(first) > 160:
        checks.append(check("first_line", "WARN",
                            "first line is %d characters" % len(first),
                            "One hook sentence, then a line break."))
    else:
        checks.append(check("first_line", "PASS",
                            "first line is %d characters" % len(first)))

    paragraphs = [p for p in re.split(r"\n\s*\n", body) if p.strip()]
    walls = [p for p in paragraphs if len(p.split()) > 90]
    if walls:
        checks.append(check("paragraphs", "WARN",
                            "%d paragraph(s) over 90 words" % len(walls),
                            "Break for mobile: one to three lines "
                            "per paragraph."))
    else:
        checks.append(check("paragraphs", "PASS",
                            "no wall-of-text paragraphs"))

    hashtags = re.findall(r"#\w+", body)
    if len(hashtags) > 8:
        checks.append(check("hashtags", "FAIL",
                            "%d hashtags is a wall, not labels" % len(hashtags),
                            "Keep a few specific labels: topic, "
                            "audience, series."))
    elif len(hashtags) > 5:
        checks.append(check("hashtags", "WARN",
                            "%d hashtags" % len(hashtags),
                            "A few specific labels describe; more "
                            "describe nothing."))
    else:
        checks.append(check("hashtags", "PASS", "%d hashtags" % len(hashtags)))

    mentions = re.findall(r"@\w+", body)
    if len(mentions) > 5:
        checks.append(check("mentions", "WARN",
                            "%d mentions" % len(mentions),
                            "Mention who is actually involved, "
                            "nobody for reach."))
    else:
        checks.append(check("mentions", "PASS",
                            "%d mentions" % len(mentions)))

    links = re.findall(r"https?://\S+", body)
    if len(links) > 2:
        checks.append(check("links", "WARN", "%d links" % len(links),
                            "One path per piece. Cut links nobody "
                            "clicks."))
    else:
        checks.append(check("links", "PASS", "%d links" % len(links)))

    bait = [p for p in BAIT if re.search(p, lower)]
    if bait:
        checks.append(check("engagement_bait", "FAIL",
                            "bait phrasing present",
                            "Ask a real question instead of "
                            "renting engagement."))
    else:
        checks.append(check("engagement_bait", "PASS",
                            "no bait phrasing"))

    stamps = []
    for ln in lines:
        m = TIMESTAMP.match(ln)
        if m:
            h = int(m.group(1)) if m.group(3) else 0
            mins = int(m.group(2)) if m.group(3) else int(m.group(1))
            secs = int(m.group(3)) if m.group(3) else int(m.group(2))
            stamps.append(h * 3600 + mins * 60 + secs)
    if stamps:
        if stamps[0] != 0:
            checks.append(check("sections", "FAIL",
                                "first section is not 0:00",
                                "Video sections start at 0:00."))
        elif stamps != sorted(stamps) or len(set(stamps)) != len(stamps):
            checks.append(check("sections", "FAIL",
                                "section timestamps do not increase",
                                "Timestamps must increase, with no "
                                "repeats."))
        elif len(stamps) < 3:
            checks.append(check("sections", "WARN",
                                "only %d sections" % len(stamps),
                                "Three or more sections make a table "
                                "of contents."))
        else:
            checks.append(check("sections", "PASS",
                                "%d sections, 0:00 first, increasing"
                                % len(stamps)))

    found_asks = [name for name, pat in ASKS.items()
                  if re.search(pat, lower)]
    if len(found_asks) > 1:
        checks.append(check("asks", "WARN",
                            "%d asks: %s" % (len(found_asks),
                                             ", ".join(found_asks)),
                            "One primary ask per piece. Two asks "
                            "is the same as none."))
    elif len(found_asks) == 1:
        checks.append(check("asks", "PASS", "one ask: " + found_asks[0]))
    else:
        checks.append(check("asks", "WARN", "no ask found",
                            "Name the one next step, or decide "
                            "this piece has none."))

    text_without_tags = re.sub(r"#\w+", "", lower)
    for kw in keywords:
        kw = kw.strip().lower()
        if not kw:
            continue
        if kw in text_without_tags:
            where = "first line" if kw in first.lower() else "body"
            checks.append(check("keyword:" + kw, "PASS",
                                "present as plain language (%s)" % where))
        elif kw.replace(" ", "") in lower.replace(" ", ""):
            checks.append(check("keyword:" + kw, "WARN",
                                "present only inside a hashtag or "
                                "split up",
                                "Write the phrase as a sentence a "
                                "person would type."))
        else:
            part = [w for w in kw.split() if w in text_without_tags]
            if part:
                checks.append(check("keyword:" + kw, "WARN",
                                    "partly present: " + ", ".join(part),
                                    "Use the whole phrase once, "
                                    "naturally."))
            else:
                checks.append(check("keyword:" + kw, "FAIL",
                                    "search phrase missing",
                                    "Put the words a person types in "
                                    "the first lines."))

    if re.search(r"\b(guaranteed|get rich|number one in the world)\b",
                 lower):
        checks.append(check("claims", "FAIL",
                            "a prohibited-style claim is present",
                            "Remove it. See prohibited-claims.md."))
    else:
        checks.append(check("claims", "PASS",
                            "no prohibited-style claim"))

    fails = [c for c in checks if c["status"] == "FAIL"]
    warns = [c for c in checks if c["status"] == "WARN"]
    verdict = "FAIL" if fails else ("REVISE" if warns else "READY")
    weakest = (fails + warns)[0] if (fails or warns) else None
    return {"verdict": verdict, "checks": checks,
            "weakest": weakest["name"] if weakest else None,
            "fix": weakest["fix"] if weakest else "Ready to publish."}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-",
                    help="caption file, or - for stdin")
    ap.add_argument("--keywords", default="",
                    help="comma-separated search phrases you want "
                         "to be found for")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = sys.stdin.read() if args.input == "-" else open(
        args.input, encoding="utf-8").read()
    if not text.strip():
        print("nothing to lint", file=sys.stderr)
        sys.exit(2)
    result = lint(text, args.keywords.split(",") if args.keywords else [])
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for c in result["checks"]:
            print("%-4s %-24s %s" % (c["status"], c["name"], c["detail"]))
            if c["fix"] and c["status"] != "PASS":
                print("     fix: " + c["fix"])
        print("verdict: " + result["verdict"])
    sys.exit(0 if result["verdict"] == "READY" else 1)


if __name__ == "__main__":
    main()
