import json
import os
import sys
from pathlib import Path

LIMIT_MAX = 199
LIMIT_MIN = 1


def load_line(repo: Path) -> str:
    raw = (repo / "entry.txt").read_text(encoding="utf-8")
    return raw.strip()


def judge_gate(line: str) -> dict:
    size = len(line)
    notes = []
    if size < LIMIT_MIN or size > LIMIT_MAX:
        notes.append(f"length {size} outside {LIMIT_MIN}..{LIMIT_MAX}")
    if not line or line.isspace():
        notes.append("blank line")
    return {"chars": size, "clean": not notes, "notes": notes}


def ship(line: str) -> Path:
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    out = dest / "entry.txt"
    out.write_text(line + "\n", encoding="utf-8", newline="\n")
    return out


def main() -> int:
    repo = Path(__file__).resolve().parent
    line = load_line(repo)
    check = judge_gate(line)
    where = ship(line)
    reread = where.read_text(encoding="utf-8").strip()
    if reread != line:
        check["clean"] = False
        check["notes"].append("artifact mismatch after ship")
    receipt = {
        "artifact": str(where),
        "bytes": where.stat().st_size,
        "chars": check["chars"],
        "gate": "pass" if check["clean"] else "fail",
        "detail": check["notes"] or ["one line within 1..199"],
    }
    print(json.dumps(receipt))
    return 0 if check["clean"] else 1


if __name__ == "__main__":
    sys.exit(main())
