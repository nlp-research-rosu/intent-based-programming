#!/usr/bin/env python3
import argparse
import shutil
import sys
from pathlib import Path


def _default_source() -> Path:
    # The skill root is the parent of this scripts/ directory, resolved relative
    # to the script itself so the installer works from any working directory.
    return Path(__file__).resolve().parents[1]


def default_destination(kind: str, repo_root: Path) -> Path:
    if kind == "workspace":
        return repo_root / ".agents" / "skills" / "intent-based-programming"
    if kind == "codex":
        return Path.home() / ".codex" / "skills" / "intent-based-programming"
    if kind == "claude":
        return Path.home() / ".claude" / "skills" / "intent-based-programming"
    return Path(kind).expanduser()


def _is_overwritable(path: Path) -> bool:
    """A destination may be deleted on --force only if it is already a skill
    (contains SKILL.md) or is an empty directory. This prevents --force from
    recursively deleting an arbitrary or mistyped path (or a symlinked tree), and
    from crashing on a path that resolves to a file rather than a directory."""
    if (path / "SKILL.md").exists():
        return True
    if not path.is_dir():
        return False
    return not any(path.iterdir())


def install_skill(source: Path, destination: Path, force: bool = False) -> Path:
    source = source.resolve()
    destination = destination.expanduser().resolve()
    if not (source / "SKILL.md").exists():
        raise FileNotFoundError(f"{source}/SKILL.md is missing")
    if destination.exists():
        if not force:
            raise FileExistsError(f"{destination} exists; pass --force to overwrite")
        if not _is_overwritable(destination):
            raise FileExistsError(
                f"refusing to delete {destination}: it is not empty and has no SKILL.md, "
                f"so it does not look like a skill directory. Remove it manually or choose "
                f"another --dest."
            )
        shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        source,
        destination,
        ignore=shutil.ignore_patterns(
            "__pycache__", "*.pyc", ".git", ".gitignore", ".DS_Store", ".pytest_cache", "eval"
        ),
    )
    return destination


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dest", default="workspace", help="workspace, codex, claude, or explicit path")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--source", type=Path, default=_default_source())
    args = parser.parse_args(argv)
    repo_root = Path.cwd()
    destination = default_destination(args.dest, repo_root)
    try:
        installed = install_skill(args.source, destination, args.force)
    except (FileNotFoundError, FileExistsError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(installed / "SKILL.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
