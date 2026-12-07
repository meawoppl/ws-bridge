"""Set the release version in the package manifest and its lockfile entry."""

import re
import subprocess
from pathlib import Path


def replace_version(path: Path, entry: str, version: str) -> None:
    original = path.read_text()
    updated, replacements = re.subn(
        rf'({entry}\nname = "ws-bridge"\nversion = ")[^"]+(")',
        lambda match: f"{match.group(1)}{version}{match.group(2)}",
        original,
    )
    if replacements != 1:
        raise SystemExit(f"Expected exactly one ws-bridge version entry in {path}")
    path.write_text(updated)


def main() -> None:
    count = subprocess.check_output(
        ["git", "rev-list", "--first-parent", "--count", "HEAD"], text=True
    ).strip()
    version = f"1.0.{int(count)}"
    replace_version(Path("Cargo.toml"), r"\[package\]", version)
    replace_version(Path("Cargo.lock"), r"\[\[package\]\]", version)
    print(version)


if __name__ == "__main__":
    main()
