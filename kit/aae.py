"""AAE pilot planner, installer and doctor. Requires Python 3.10+ and Git."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import stat
import subprocess
import sys
import tempfile

SOURCE = Path(__file__).resolve().parents[1]
SETTINGS = "spikes/aae/output/_kit/project.json"
DIRECTOR = ".claude/agents/director.md"
PILOT = (
    "architecture-loop/SKILL.md",
    "architecture-loop/LOOP.md",
    "consume-architecture/SKILL.md",
)
REQUIRED = {
    "project instructions": ("CLAUDE.md", "work/README.md"),
    "architecture references": ("docs/REQUIREMENTS.md", "docs/adr/",
                                "docs/ARCHITECTURE.md", "docs/architecture/components.json"),
    "preview planning": (DIRECTOR, "work/_templates/intent.md", "work/_templates/plan.md",
                         ".claude/skills/shape-intent/SKILL.md",
                         ".claude/skills/plan-intent/SKILL.md"),
}
RUN = ".claude/skills/run-batch/SKILL.md"
STACK = {"package.json": "Node.js", "pnpm-lock.yaml": "pnpm",
         "tsconfig.base.json": "TypeScript", "tsconfig.json": "TypeScript",
         "pyproject.toml": "Python", "Cargo.toml": "Rust"}


def git(root, *args, optional=False):
    # Respect Git's ownership checks. Do not inherit another checkout's index.
    env = {k: v for k, v in os.environ.items() if k.upper() not in {
        "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"}}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0", GIT_NO_LAZY_FETCH="1")
    result = subprocess.run(
        ["git", "--no-pager", "-c", "core.fsmonitor=false", "-C", str(root), *args],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, stdin=subprocess.DEVNULL)
    if optional and result.returncode == 1:
        return ""
    if result.returncode:
        raise ValueError(f"Git {args[0]} failed in {root}. Check checkout access and Git ownership.")
    return result.stdout.decode("utf-8").strip()


def reserved(part):
    if hasattr(os.path, "isreserved"):
        return os.path.isreserved(part)
    return PureWindowsPath(part).is_reserved()


def local(root, name):
    """Accept only ordinary relative paths, with no links or Windows reparse points."""
    parts = name.split("/")
    if any(p in ("", ".", "..") or p.endswith((" ", ".")) or
           "\\" in p or ":" in p or reserved(p) for p in parts):
        raise ValueError(f"unsafe relative path: {name}")
    path = root
    for index, part in enumerate(parts):
        path /= part
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError(f"link or reparse point: {path}")
        if index < len(parts) - 1 and not stat.S_ISDIR(info.st_mode):
            raise ValueError(f"expected directory: {path}")
        if not (stat.S_ISREG(info.st_mode) or stat.S_ISDIR(info.st_mode)):
            raise ValueError(f"unsupported file type: {path}")
    if not path.resolve().is_relative_to(root):
        raise ValueError(f"path outside checkout: {path}")
    return path


def unique(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"duplicate setting: {key}")
        data[key] = value
    return data


def configuration(root, args):
    settings = local(root, SETTINGS)
    defaults = dict(schema=1, profile="pilot", delivery="native", director=DIRECTOR,
                    defaultMode="preview", observer="optional")
    if settings.exists():
        data = json.loads(settings.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        if not isinstance(data, dict):
            raise ValueError("expected an object in " + SETTINGS)
        for key, value in data.items():
            if key == "project":
                if not isinstance(value, str) or not value.strip():
                    raise ValueError("invalid project setting")
            elif key == "observer":
                if value not in ("optional", "disabled"):
                    raise ValueError("unsupported observer setting")
            elif key not in defaults or type(value) is not type(defaults[key]) or value != defaults[key]:
                raise ValueError(f"unsupported pilot setting: {key}")
        defaults.update(data)
    stack = sorted({hint for path, hint in STACK.items() if local(root, path).is_file()})
    print("Stack hints:", ", ".join(stack) or "unknown")
    project = args.project if args.project is not None else defaults.get("project")
    package = root / "package.json"
    if project is None and package.is_file():
        metadata = json.loads(package.read_text(encoding="utf-8-sig"))
        name = metadata.get("name") if isinstance(metadata, dict) else None
        if isinstance(name, str) and name.strip() and name.casefold() != root.name.casefold():
            print(f"Checkout {root.name!r} and package {name!r} differ.")
            if args.non_interactive or not sys.stdin.isatty():
                raise ValueError("select a project name with --project")
            project = input(f"Project name [{root.name}]: ") or root.name
    if project is None:
        project = root.name
    if not project.strip() or not project.isprintable():
        raise ValueError("invalid project name")
    defaults["project"] = project
    print("Settings:", settings if settings.exists() else "pilot defaults")
    print("Configuration:", json.dumps(defaults, sort_keys=True))
    return defaults


def inventory(root, plan=None):
    seen = set()
    counts = dict(create=0, match=0, conflict=0)
    for item in PILOT:
        source = local(SOURCE, "pilot/" + item)
        target = local(root, ".claude/skills/" + item)
        key = str(target).casefold()
        if key in seen:
            raise ValueError(f"duplicate destination: {target}")
        seen.add(key)
        content = source.read_bytes()
        if not target.exists():
            action = "create"
            if git(root, "ls-files", "--", ".claude/skills/" + item):
                print("BLOCK tracked deletion:", target)
                action = "conflict"
        elif target.is_file() and target.read_bytes() == content:
            action = "match"
        else:
            action = "conflict"
        if plan is not None:
            plan[".claude/skills/" + item] = dict(
                owner="kit" if action == "create" else "external",
                sha256=digest(content), id=identity(target) if action == "match" else None)
        counts[action] += 1
        print(f"{action.upper():8} {source} -> {target}")
        print("         source SHA256", hashlib.sha256(content).hexdigest())
    print("Inventory:", ", ".join(f"{v} {k}" for k, v in counts.items()))
    return counts


def prerequisites(root, config):
    blocked = False
    for impact, paths in REQUIRED.items():
        for name in paths:
            path = local(root, name.rstrip("/"))
            present = path.is_dir() if name.endswith("/") else path.is_file()
            if not present:
                print(f"BLOCK {impact} missing or wrong type: {name}")
                blocked = True
    notes = "spikes/aae/output"
    if (not git(root, "check-ignore", "--", notes + "/", optional=True)
            or not git(root, "check-ignore", "--", SETTINGS, optional=True)
            or git(root, "ls-files", "--", notes)):
        print(f"BLOCK local pilot notes must be ignored and untracked: {notes}/")
        blocked = True
    if not local(root, RUN).is_file():
        print("Delivery only: missing", RUN)
    if config["observer"] == "optional":
        print("Optional observer:", "present" if (SOURCE / "pilot/observer/observe.py").is_file()
              else "missing, inspect manually")
    return blocked


RECORD = "spikes/aae/output/_kit/install.json"
DESTINATIONS = tuple(".claude/skills/" + item for item in PILOT)


def identity(path):
    info = path.stat()
    if not info.st_ino:
        raise ValueError(f"file identity unavailable: {path}")
    return [info.st_dev, info.st_ino]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encoded(data):
    return (json.dumps(data, sort_keys=True, indent=2) + "\n").encode()


def receipt(record):
    # Catch accidental edits to ownership data. This is not authentication.
    return encoded({**record, "checksum": digest(encoded(record))})


def publish(path, content, *, replace=False, before_link=None):
    """Publish complete bytes only. Never replace a destination or user settings."""
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".aae-", delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            temp.unlink()
            raise
    try:
        if replace:
            os.replace(temp, path)
        else:
            if before_link:
                before_link(identity(temp))
            os.link(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def read_record(root):
    path = local(root, RECORD)
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    invalid = ValueError(f"invalid installation record: {path}")
    if not isinstance(data, dict) or data.pop("checksum", None) != digest(encoded(data)):
        raise invalid
    if (type(data.get("schema")) is not int
            or data["schema"] != 1 or data.get("phase") not in ("pending", "installed", "rollback")
            or not isinstance(data.get("revision"), str)
            or not isinstance(data.get("files"), dict) or set(data["files"]) != set(DESTINATIONS)
            or not isinstance(data.get("directories"), dict)
            or not data["directories"].keys() <= {p.rsplit("/", 1)[0] for p in DESTINATIONS}):
        raise invalid

    def valid_id(value):
        return isinstance(value, list) and len(value) == 2 and all(type(i) is int for i in value)

    if not all(valid_id(v) for v in data["directories"].values()):
        raise invalid
    for entry in data["files"].values():
        if (not isinstance(entry, dict) or entry.get("owner") not in ("kit", "external")
                or not isinstance(entry.get("sha256"), str) or len(entry["sha256"]) != 64
                or not (valid_id(entry.get("id")) or
                        (data["phase"] != "installed" and entry.get("id") is None))):
            raise invalid
    return data


def check_record(root, record, rollback=False):
    """Preflight the whole set before uninstalling any file."""
    if not rollback and record["phase"] != "installed":
        raise ValueError(f"unfinished {record['phase']}, inspect {RECORD} and run rollback")
    for name, entry in record["files"].items():
        if rollback and entry["owner"] == "external":
            print("KEEP external", name)
            continue
        path = local(root, name)
        if rollback and not path.exists():
            continue
        if (not path.is_file() or identity(path) != entry["id"]
                or digest(path.read_bytes()) != entry["sha256"]):
            raise ValueError(f"changed or unverified file, preserved: {name}")
        if entry["owner"] == "kit" and git(root, "ls-files", "--", name):
            raise ValueError(f"tracked Kit file, preserved: {name}")


def rollback(root, apply):
    record = read_record(root)
    if not record:
        print("No Kit installation record. Nothing to remove.")
        return
    if git(root, "ls-files", "--", RECORD):
        raise ValueError("tracked installation record, preserved")
    check_record(root, record, rollback=True)
    targets = [name for name, item in record["files"].items()
               if item["owner"] == "kit" and local(root, name).exists()]
    for name in targets:
        print("REMOVE", name)
    print("KEEP user settings", SETTINGS)
    print("REMOVE", RECORD)
    if not apply:
        return
    journal = local(root, RECORD)
    record["phase"] = "rollback"
    publish(journal, receipt(record), replace=True)
    for name in targets:
        path = local(root, name)
        entry = record["files"][name]
        if identity(path) != entry["id"] or digest(path.read_bytes()) != entry["sha256"]:
            raise ValueError(f"changed during rollback, preserved: {name}")
        path.unlink()
    for name, expected in record["directories"].items():
        folder = local(root, name)
        if folder.is_dir() and identity(folder) == expected and not any(folder.iterdir()):
            folder.rmdir()
    journal.unlink()
    print("Rollback complete.")


def install(root, config, plan, revision, settings_before):
    # Recheck both the source bytes and the exact target observations before any writes.
    settings = local(root, SETTINGS)
    if (settings.read_bytes() if settings.exists() else None) != settings_before:
        raise ValueError("project settings changed during planning")
    for item, name in zip(PILOT, DESTINATIONS):
        path = local(root, name)
        entry = plan[name]
        source = local(SOURCE, "pilot/" + item).read_bytes()
        if digest(source) != entry["sha256"]:
            raise ValueError(f"source changed during planning: {item}")
        if entry["owner"] == "external":
            if identity(path) != entry["id"] or path.read_bytes() != source:
                raise ValueError(f"external file changed during planning: {name}")
        elif path.exists() or git(root, "ls-files", "--", name):
            raise ValueError(f"destination appeared or tracked deletion: {name}")

    journal = local(root, RECORD)
    record = dict(schema=1, revision=revision, phase="pending", directories={}, files=plan)
    journal.parent.mkdir(parents=True, exist_ok=True)
    publish(journal, receipt(record))
    try:
        if settings_before is None:
            publish(local(root, SETTINGS), encoded(config))
        for item, name in zip(PILOT, DESTINATIONS):
            entry = plan[name]
            if entry["owner"] == "external":
                print("KEEP external", name)
                continue
            path = local(root, name)
            if not path.parent.exists():
                path.parent.mkdir()
                record["directories"][name.rsplit("/", 1)[0]] = identity(path.parent)
                publish(journal, receipt(record), replace=True)
            content = local(SOURCE, "pilot/" + item).read_bytes()
            if digest(content) != entry["sha256"]:
                raise ValueError(f"source changed: {item}")

            def remember(file_id):
                # Persist ownership evidence before the exclusive link can become visible.
                entry["id"] = file_id
                publish(journal, receipt(record), replace=True)
                local(root, name)

            publish(path, content, before_link=remember)
            print("CREATED", name)
        record["phase"] = "installed"
        check_record(root, record)
        publish(journal, receipt(record), replace=True)
        print("Installed. Record:", journal)
    except BaseException:
        print(f"Interrupted. Inspect {journal} and run rollback --dry-run.", file=sys.stderr)
        raise


def main():
    parser = argparse.ArgumentParser(prog="aae", allow_abbrev=False, description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "doctor", "rollback"):
        cmd = commands.add_parser(name, allow_abbrev=False)
        cmd.add_argument("--target", type=Path, required=True)
        if name != "rollback":
            cmd.add_argument("--project", help="project label for new settings or inspection")
        cmd.add_argument("--non-interactive", action="store_true", help="never prompt")
        if name == "init":
            cmd.add_argument("--profile", choices=["pilot"], required=True)
        if name != "doctor":
            mode = cmd.add_mutually_exclusive_group(required=True)
            mode.add_argument("--dry-run", action="store_true")
            mode.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        root = Path(git(args.target.resolve(strict=True), "rev-parse", "--show-toplevel")).resolve(strict=True)
        apply = getattr(args, "apply", False)
        print("Apply" if apply else "Read-only", args.command, "| checkout:", root)
        if args.command == "rollback":
            rollback(root, apply)
            return 0
        print("Target HEAD:", git(root, "rev-parse", "--verify", "--quiet", "HEAD",
                                  optional=True) or "unborn")
        print("Remote configured:", "yes" if git(root, "remote") else "no")
        revision = git(SOURCE, "rev-parse", "--verify", "HEAD")
        print("AAE HEAD:", revision, "(working files below)")
        settings = local(root, SETTINGS)
        before = settings.read_bytes() if settings.exists() else None
        config = configuration(root, args)
        plan = {}
        counts = inventory(root, plan)
        blocked = prerequisites(root, config) or bool(counts["conflict"])
        record = read_record(root)
        if record:
            print("Installation:", record["phase"], record["revision"])
            if not blocked:
                check_record(root, record)
            if before is None:
                print("BLOCK missing project settings. Restore them or roll back.")
                blocked = True
        elif args.command == "init":
            print("KEEP" if before is not None else "CREATE", SETTINGS)
            print("CREATE", RECORD)
        ready = not blocked and not counts["create"]
        print("Pre-install inventory:" if apply else "Preview file checks:",
              "pass" if ready else "blocked" if blocked else "blocked (missing files)")
        if args.command == "init":
            if apply and not blocked:
                if record:
                    print("Already installed. No changes.")
                else:
                    install(root, config, plan, revision, before)
                return 0
            print("Plan:", "blocked" if blocked else "valid", "| no writes")
            return int(blocked)
        return int(not ready)
    except (OSError, ValueError, EOFError, RuntimeError) as exc:
        print("Cannot complete command:", exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
