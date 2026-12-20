"""Local exhibit-reference preflight for fictional repair-document packets."""
import json
import sys
from pathlib import Path

def check(packet):
    if not isinstance(packet, dict) or set(packet) != {"inventory", "references"}:
        raise ValueError("expected inventory and references")
    def rows(name):
        value = packet[name]
        if not isinstance(value, list) or not value:
            raise ValueError(f"{name} must be a nonempty list")
        for row in value:
            if not isinstance(row, dict) or set(row) != {"id", "revision"}:
                raise ValueError(f"invalid {name} row")
            i, r = row["id"], row["revision"]
            if not isinstance(i, str) or not i.strip() or i != i.strip() or type(r) is not int or r < 1:
                raise ValueError("invalid ID or revision")
            yield i, r
    current = {}
    for i, r in rows("inventory"):
        if i in current:
            raise ValueError(f"ambiguous inventory ID: {i}")
        current[i] = r
    seen = set()
    result = []
    for i, r in rows("references"):
        flags = []
        if (i,r) in seen:
            flags.append("duplicate")
        seen.add((i,r))
        active = current.get(i)
        if active is None or r > active:
            flags.append("missing")
        elif r < active:
            flags.append("superseded")
        result.append(dict(id=i, revision=r, inventory_revision=active, flags=flags))
    return dict(status="HOLD" if any(x["flags"] for x in result) else "READY", rows=result)

def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result

def main(args):
    try:
        if len(args) != 1:
            raise ValueError("usage: python main.py PACKET.json")
        result = check(json.loads(Path(args[0]).read_text(encoding="utf-8"), object_pairs_hook=unique_pairs))
    except (OSError, ValueError, RecursionError) as exc:
        print(f"Invalid packet: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return int(result["status"] == "HOLD")

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
