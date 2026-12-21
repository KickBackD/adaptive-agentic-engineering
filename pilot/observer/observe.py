"""Read-only structural observations for a numbered architecture preview."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from datetime import datetime, timezone


AC = r"\bAC-(\d+)-[1-9]\d*\b"
OUTPUTS = ("intent-preview.md", "plan-preview.md")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(folder, name, optional=False):
    path = folder / name
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"expected regular file: {name}")
    try:
        return path.read_bytes()
    except FileNotFoundError:
        if optional:
            return b""
        raise ValueError(f"missing {name}") from None


def section(text, name):
    match = re.search(r"^## " + re.escape(name) + r"[ \t]*\r?$\n(.*?)(?=^##? |\Z)",
                      text, re.M | re.S | re.I)
    if not match:
        raise ValueError(f"missing heading: {name}")
    return match[1]


def ids(pattern, text):
    return {m[0] for m in re.finditer(pattern, text)}


def rows(text, heading):
    for line in section(text, heading).splitlines():
        if line.strip().startswith("|"):
            yield [cell.strip() for cell in line.strip().strip("|").split("|")]


def brief(folder):
    packet = read(folder, "packet.md")
    text = packet.decode("utf-8-sig")
    headings = ("Identity", "Problem and outcome", "Direction", "Evidence", "Authority and assurance")
    return {
        "scope": "packet excerpts only, confirm current assignment and live facts separately",
        "packet": digest(packet),
        "excerpts": {name: section(text, name).strip() for name in headings},
    }


def snapshot(packet, previous):
    text = packet.decode("utf-8-sig")
    issue = re.search(r"\bissue #(\d+)\b", section(text, "Identity"), re.I)
    if not issue:
        raise ValueError("expected Issue #N in Identity")
    evidence = section(text, "Evidence")
    examples = re.findall(r"^-[ \t]+(E[1-9]\d*)[ \t]+\S", evidence, re.M)
    if not examples or len(set(examples)) != len(examples) or ids(r"\bE\d+\b", evidence) != set(examples):
        raise ValueError("expected distinct E-number bullets in Evidence")
    return {
        "packet": digest(packet),
        "issue": issue[1],
        "examples": examples,
        "feedback_bytes": len(previous),
        "feedback_prefix": digest(previous),
        "observer": digest(Path(__file__).read_bytes()),
    }


def coverage(snapshot, intent, plan, entry):
    issues = []
    defined = re.findall(r"^-\s+\*\*(AC-\d+-[1-9]\d*)\*\*\s+\S",
                         section(intent, "Acceptance criteria"), re.M)
    criteria = set(defined)
    issue = re.search(r"^issue:[ \t]*(\d+)[ \t]*\r?$", intent, re.M)
    if not criteria or len(criteria) != len(defined):
        issues.append("expected distinct numbered acceptance criteria")
    if criteria != ids(AC, section(intent, "Acceptance criteria")):
        issues.append("unrecognized criterion reference or format")
    if not issue or issue[1] != snapshot["issue"] or any(ac.split("-")[1] != issue[1] for ac in criteria):
        issues.append("packet, intent and criterion issue numbers must match")

    links = re.findall(r"^-\s+(E[1-9]\d*)\s*->\s*(AC-\d+-[1-9]\d*)[ \t]*\r?$", entry, re.M)
    tested = {row[0] for row in rows(plan, "Test plan")
              if len(row) >= 3 and re.fullmatch(AC, row[0]) and row[1] and row[2]}
    tickets = [row for row in rows(plan, "Steps") if row[0].isdigit()]
    assigned = set()
    for row in tickets:
        if len(row) < 4 or not all(row[1:3]) or not ids(AC, row[3]):
            issues.append(f"ticket {row[0]} needs description, files and ACs")
        else:
            assigned.update(ids(AC, row[3]))
    if not tickets or tickets[0][0] != "1":
        issues.append("missing first ticket")

    for label, expected, actual in (
        ("feedback example", set(snapshot["examples"]), {e for e, _ in links}),
        ("feedback criterion", criteria, {ac for _, ac in links}),
        ("test row", criteria, tested),
        ("ticket coverage", criteria, assigned),
    ):
        for item in sorted(expected - actual):
            issues.append(f"missing {label}: {item}")
        for item in sorted(actual - expected):
            issues.append(f"unknown {label}: {item}")
    return issues


def check(folder, baseline):
    feedback = read(folder, "feedback.md")
    current = snapshot(read(folder, "packet.md"), feedback)
    if not isinstance(baseline, dict) or baseline.keys() != current.keys():
        raise ValueError("missing or invalid starting snapshot")
    for key in ("packet", "issue", "examples", "observer"):
        if current[key] != baseline[key]:
            raise ValueError(f"{key} changed since start, reconcile before restarting")
    size = baseline["feedback_bytes"]
    if type(size) is not int or not 0 <= size <= len(feedback) or digest(feedback[:size]) != baseline["feedback_prefix"]:
        raise ValueError("prior feedback changed")
    previews = {name: read(folder, name) for name in OUTPUTS}
    issues = coverage(current, previews["intent-preview.md"].decode("utf-8-sig"),
                      previews["plan-preview.md"].decode("utf-8-sig"), feedback[size:].decode("utf-8-sig"))
    return {
        "scope": "preview structure only",
        "observed_utc": datetime.now(timezone.utc).isoformat(),
        "snapshot": current,
        "outputs": {name: digest(data) for name, data in previews.items()},
        "issues": issues,
        "result": "gaps" if issues else "covered",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("brief", "start", "check"))
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "brief":
            print(json.dumps(brief(args.folder), indent=2))
            return 0
        if args.action == "start":
            print(json.dumps(snapshot(read(args.folder, "packet.md"),
                                      read(args.folder, "feedback.md", optional=True))))
            return 0
        if sys.stdin.isatty():
            raise ValueError("pipe the start JSON into check")
        result = check(args.folder, json.load(sys.stdin))
        print(json.dumps(result))
        return int(bool(result["issues"]))
    except (OSError, ValueError) as error:
        print(json.dumps({"result": "blocked", "reason": str(error)}))
        return 2


if __name__ == "__main__":
    sys.exit(main())
