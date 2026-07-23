from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_NAMES = {
    "MANIFEST.repository.json",
    "MANIFEST.sha256",
}
EXCLUDED_PARTS = {
    "__pycache__",
    ".worldmodel",
    ".git",
    ".venv",
}
WORD_RE = re.compile(r"\b[\w'-]+\b")


def include(path: Path) -> bool:
    relative = path.relative_to(ROOT)
    return (
        path.is_file()
        and path.name not in EXCLUDED_NAMES
        and not any(part in EXCLUDED_PARTS for part in relative.parts)
        and path.suffix != ".pyc"
    )


def main() -> None:
    paths = sorted(path for path in ROOT.rglob("*") if include(path))
    records: list[dict[str, object]] = []
    checksum_lines: list[str] = []
    for path in paths:
        data = path.read_bytes()
        relative = path.relative_to(ROOT).as_posix()
        digest = sha256(data).hexdigest()
        record: dict[str, object] = {
            "path": relative,
            "bytes": len(data),
            "sha256": digest,
        }
        if path.suffix.lower() in {".md", ".txt", ".py", ".json", ".cff"}:
            try:
                text = data.decode("utf-8")
                record["regex_word_count"] = len(WORD_RE.findall(text))
                record["lines"] = text.count("\n")
            except UnicodeDecodeError:
                pass
        records.append(record)
        checksum_lines.append(f"{digest}  {relative}")
    manifest = {
        "project": "WORLDMODEL",
        "version": "0.2.0",
        "generated_at": "2026-07-23",
        "hash_algorithm": "sha256",
        "file_count": len(records),
        "total_bytes": sum(int(item["bytes"]) for item in records),
        "files": records,
    }
    (ROOT / "MANIFEST.repository.json").write_text(
        json.dumps(manifest, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    (ROOT / "MANIFEST.sha256").write_text(
        "\n".join(checksum_lines) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({k: manifest[k] for k in ("file_count", "total_bytes")}, indent=2))


if __name__ == "__main__":
    main()

