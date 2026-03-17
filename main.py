import os
import hashlib
from collections import defaultdict

def hash_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def find_duplicates(folder):
    hashes = defaultdict(list)
    for root, _, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)
            hashes[hash_file(path)].append(path)
    duplicates = {h: paths for h, paths in hashes.items() if len(paths) > 1}
    return duplicates

if __name__ == "__main__":
    folder = input("Enter folder path (or . for current): ").strip() or "."
    dupes = find_duplicates(folder)
    if not dupes:
        print("No duplicates found.")
    else:
        print(f"Found {len(dupes)} duplicate groups:")
        for paths in dupes.values():
            print()
            for p in paths:
                print(f"  {p}")
