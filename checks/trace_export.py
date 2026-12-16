"""Follow direct references in MIT's pinned lean4export solution for project 05.

Run with Python 3.9+ and zstd. This is a read-only graph inspection. The
independent kernel checks are Sutherland's. No trust is placed in a statement
placeholder or in the order in which theorems occur in the export.
"""
import hashlib
import json
import subprocess
import sys

SHA256 = "2741e9684f266dbe8d1378d64ebbcfb099177da0992f1d625ab5fda9fb0cda91"
ROOT = "EllipticPrimitiveDivisorsProof.theoremProved"
NS = "Arithmetic.AckermannBounds.NatCastFloorEqFloorLeFloorTheory."
EXISTS = NS + "exists_ellipticPrimitiveDivisor"
AUX = NS + "explicitInequalitiesArithmetic"
FLOOR = NS + "zeroLeTwoLeFloor"
COND = "Corollaries.CastRingHomSeparableCondition_8"
EXP = "Arithmetic.AckermannBounds.OfNatLeAbsPosTheory.explicitInequalities_11"
WANT = {ROOT, EXISTS, AUX, FLOOR, COND, EXP}
PREFIXES = {s.rsplit(".", 1)[0] for s in WANT}
for s in list(PREFIXES):
    while "." in s:
        s = s.rsplit(".", 1)[0]
        PREFIXES.add(s)

def trace(stream):
    names = {0: ""}
    marked = {}
    declarations = {}
    active = False
    for line in stream:
        if line.startswith(b'{"in":'):
            entry = json.loads(line)
            item = entry.get("str")
            if not item or item["pre"] not in names:
                continue
            full = (names[item["pre"]] + "." + item["str"]).lstrip(".")
            if full in PREFIXES or full in WANT:
                names[entry["in"]] = full
                if full in WANT:
                    active = True
            continue
        if not active:
            continue
        obj = json.loads(line)
        if "thm" in obj:
            row = obj["thm"]
            name = names.get(row["name"])
            if name in WANT:
                declarations[name] = (marked.get(row["type"], set()),
                                      marked.get(row["value"], set()))
                if name == ROOT:
                    break
        elif "ie" in obj:
            if "const" in obj:
                name = names.get(obj["const"]["name"])
                if name in WANT:
                    marked[obj["ie"]] = {name}
            else:
                # Only ordinary expression children. Never follow a binder's
                # name index, which is independent of the expression index.
                for key in ("app", "lam", "forallE", "letE", "proj", "mdata"):
                    if key not in obj:
                        continue
                    refs = set()
                    for tag in ("arg", "fn", "type", "value", "body", "struct", "expr"):
                        child = obj[key].get(tag)
                        if child in marked:
                            refs.update(marked[child])
                    if refs:
                        marked[obj["ie"]] = refs
                    break
    for name, field, target in [(ROOT, 1, EXISTS), (EXISTS, 1, FLOOR),
                                (EXISTS, 1, AUX), (AUX, 0, COND), (AUX, 0, EXP)]:
        if target not in declarations.get(name, (set(), set()))[field]:
            raise SystemExit(f"Missing edge from {name} to {target}")
        print(name, ("type" if field == 0 else "proof"), "->", target)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 trace_export.py FILE.ndjson.zst")
    digest = hashlib.sha256()
    def records(stream):
        pending = b""
        while True:
            block = stream.read(1024 * 1024)
            if not block:
                if pending:
                    yield pending
                return
            digest.update(block)
            rows = (pending + block).split(b"\n")
            pending = rows.pop()
            yield from rows
    with subprocess.Popen(["zstd", "-dc", "--", sys.argv[1]], stdout=subprocess.PIPE) as proc:
        lines = records(proc.stdout)
        trace(lines)
        for line in lines:
            pass
        if proc.wait():
            raise SystemExit("zstd failed")
    if digest.hexdigest() != SHA256:
        raise SystemExit("Unexpected export SHA-256: " + digest.hexdigest())
    print("Uncompressed solution SHA-256 verified:", SHA256)
