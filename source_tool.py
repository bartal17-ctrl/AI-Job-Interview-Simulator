"""Import selected assigned caption tracks privately; display short time-local excerpts for study."""
import argparse
import hashlib
import html
import json
from pathlib import Path, PurePosixPath
import re
import zipfile

ROOT = Path(__file__).resolve().parent
KB = ROOT / "knowledge_base"
PRIVATE = KB / "private"
INVENTORY = {x["id"]: x for x in json.loads((KB / "youtube_inventory.json").read_text(encoding="utf-8"))}
CARDS = {x["id"]: x for x in json.loads((KB / "cards.json").read_text(encoding="utf-8"))}

def import_tracks(path):
    staged = {}
    with zipfile.ZipFile(path) as archive:
        names = {}
        for member in archive.infolist():
            if member.is_dir():
                continue
            name = PurePosixPath(member.filename.replace(chr(92), "/")).name
            if name in names:
                raise SystemExit(f"Duplicate filename: {name}")
            names[name] = member
        for item in INVENTORY.values():
            name = item["selected"]
            if name not in names:
                raise SystemExit(f"Missing required caption: {name}")
            member = names[name]
            if member.file_size > 10000000:
                raise SystemExit("Unexpected caption size.")
            data = archive.read(member)
            if hashlib.sha256(data).hexdigest() != item["sha256"]:
                raise SystemExit(f"Caption hash mismatch: {name}")
            staged[name] = data
    PRIVATE.mkdir(exist_ok=True)
    for name, data in staged.items():
        path = PRIVATE / name
        if path.exists() and path.read_bytes() != data:
            raise SystemExit(f"Refusing to overwrite changed source: {name}")
        path.write_bytes(data)
    print(f"Imported {len(staged)} verified caption tracks into ignored knowledge_base/private/.")

def seconds(value):
    return sum(float(x) * 60**i for i,x in enumerate(reversed(value.split(":"))))

def excerpt(id):
    card = CARDS[id]
    inv = INVENTORY.get(id)
    if not inv:
        print(f"Academy source: {card['url']} — {card['anchor']}")
        return
    path = PRIVATE / inv["selected"]
    if not path.exists():
        print(f"Private source not imported. Use the grounded card and source URL: {card['url']}")
        return
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != inv["sha256"]:
        raise SystemExit("Source hash mismatch.")
    text = raw.decode("utf-8-sig")
    for anchor in card["anchor"].split(";"):
        target = seconds(anchor.strip())
        print(f"\nSOURCE {id} @ {anchor.strip()}:")
        previous = []
        for block in re.split(r"\r?\n\r?\n", text):
            m = re.search(r"(?m)^([0-9:.]+)\s+-->\s+([0-9:.]+).*\n([\s\S]+)", block)
            if not m or not target - 8 <= seconds(m[1]) <= target + 34: continue
            tokens = html.unescape(re.sub(r"<[^>]*>", "", m[3])).split()
            k = max((k for k in range(1,min(len(previous),len(tokens))+1) if previous[-k:] == tokens[:k]), default=0)
            if tokens[k:]: print(m[1], " ".join(tokens[k:]))
            previous.extend(tokens[k:])

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    subs=parser.add_subparsers(dest="command",required=True)
    imp=subs.add_parser("import"); imp.add_argument("archive",type=Path)
    exc=subs.add_parser("excerpt"); exc.add_argument("id",choices=sorted(CARDS))
    args=parser.parse_args()
    if args.command=="import": import_tracks(args.archive)
    else: excerpt(args.id)
