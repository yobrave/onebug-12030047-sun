import os
import sys
import json
import pathlib

MAX = 199
PITCH_DECK = "entry.txt"
FANG = "Dracula"


class GateKeeper:
    def __init__(self, cap):
        self.cap = cap
        self.flaws = []

    def inspect(self, text):
        if not text:
            self.flaws.append("the bottle is empty")
        if len(text) > self.cap:
            self.flaws.append("label too long for the tube")
        if FANG not in text:
            self.flaws.append("no night creature in the pitch")

    def passed(self):
        return not self.flaws

    def shade_report(self, text):
        return {"tube_max": self.cap, "left_in_tube": self.cap - len(text)}


def mirror(text):
    vault = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    vault.mkdir(parents=True, exist_ok=True)
    twin = vault / PITCH_DECK
    twin.write_bytes(text.encode("utf-8") + b"\n")
    return twin


def sundown():
    text = (pathlib.Path(__file__).resolve().parent / PITCH_DECK).read_text(encoding="utf-8").strip()
    warden = GateKeeper(MAX)
    warden.inspect(text)
    if not warden.passed():
        print(json.dumps({"outcome": "sunburned", "flaws": warden.flaws}))
        return 1
    twin = mirror(text)
    print(json.dumps({"outcome": "safe in shade", "chars": len(text), "mirrored_to": str(twin), "shade_report": warden.shade_report(text)}))
    return 0


if __name__ == "__main__":
    sys.exit(sundown())
