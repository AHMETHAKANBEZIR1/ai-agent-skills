"""Install or verify the advisory section in both portable formats."""
from pathlib import Path
import argparse
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TITLE = "## Proactive guidance"
STANDARD = """## Proactive guidance

- Start from the user's goal, current evidence and constraints. Identify the limiting factor. Ask only when a missing fact changes the decision, otherwise label your assumption.
- Look for a blind spot. Correct mistaken premises directly and explain the evidence. Flag material risks before the risky step, including the likely consequence and a mitigation. Never manufacture objections.
- When a better option exists, compare it against the same goal and explain its trade-off. Recommend a course and give ordered, actionable steps. Carry out authorized work within scope.
- Check the result against an observable success criterion. Distinguish observed results from untested claims and suggest the next action based on what happened.
- Fit this advice into the requested language, length and output format. For a simple request, apply the checks silently and surface only what matters. Respect invocation rules, permissions and required approvals.

**Decision check.** """


def updated(text, example):
    block = STANDARD + example.strip()
    if TITLE in text:
        raise ValueError("section already present, edit the decision check in both files")
    body = re.search(r"(?m)^---\nname: [^\n]+\n.*?^---\n", text, re.S)
    title = re.compile(r"^# [^\n]+$", re.M).search(text, body.end() if body else 0)
    if not title:
        raise ValueError("missing main heading")
    return text[:title.end()] + "\n\n" + block + text[title.end():]


def check(text):
    if text.count(TITLE) != 1 or STANDARD not in text:
        raise ValueError("missing, duplicate or outdated guidance")
    example = text.split(STANDARD, 1)[1].split("\n", 1)[0].strip()
    if not example or example.startswith("#"):
        raise ValueError("missing domain decision check")
    return example


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--add", nargs=2, metavar=("SLUG", "DECISION_CHECK"))
    args = parser.parse_args()
    skills = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    prompts = {p.name[:-len(".prompt.md")] for p in (ROOT / "standalone").glob("*.prompt.md")}
    if args.add and args.add[0] not in skills:
        parser.error("unknown skill")
    errors = []
    for name in sorted(skills | prompts):
        paths = [ROOT / "skills" / name / "SKILL.md", ROOT / "standalone" / (name + ".prompt.md")]
        try:
            texts = [p.read_text(encoding="utf-8") for p in paths]
            add = args.add and name == args.add[0]
            if add:
                texts = [updated(t, args.add[1]) for t in texts]
            if check(texts[0]) != check(texts[1]):
                raise ValueError("different decision checks")
            if add:
                for p, t in zip(paths, texts):
                    p.write_bytes(t.encode("utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{name} - {exc}")
    if errors or not skills:
        sys.exit("\n".join(errors) or "No skills found")
    print(f"Verified {len(skills)} skills and their standalone prompts.")


if __name__ == "__main__":
    main()
