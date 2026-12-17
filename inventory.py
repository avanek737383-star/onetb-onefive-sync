#!/usr/bin/env python3
"""Read-only inventory/diff for two directory trees. Never writes."""
import argparse, hashlib, json, os, sys
from pathlib import Path

def scan(root):
    root = Path(root); out = {}
    for p in sorted(root.rglob("*")):
        if p.is_file() and not p.is_symlink():
            out[str(p.relative_to(root))] = p.stat().st_size
    return out

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def diff(a_root, b_root, hash_check=False):
    a, b = scan(a_root), scan(b_root)
    only_a = sorted(set(a) - set(b)); only_b = sorted(set(b) - set(a))
    size_diff = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    hash_diff = []
    if hash_check:
        for k in sorted(set(a) & set(b)):
            if a[k] == b[k] and digest(Path(a_root)/k) != digest(Path(b_root)/k):
                hash_diff.append(k)
    return {"a_files": len(a), "b_files": len(b),
            "a_bytes": sum(a.values()), "b_bytes": sum(b.values()),
            "only_a": only_a, "only_b": only_b,
            "size_diff": size_diff, "hash_diff": hash_diff,
            "identical": not (only_a or only_b or size_diff or hash_diff)}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("a"); ap.add_argument("b")
    ap.add_argument("--hash", action="store_true")
    args = ap.parse_args()
    print(json.dumps(diff(args.a, args.b, args.hash), indent=2))
