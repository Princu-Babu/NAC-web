import os, json, hashlib
from PIL import Image

def fast_deduplicate():
    with open(r"d:\NAC\wev\assets\data\group_stream_photos.json", "r") as f:
        photos = json.load(f)

    seen_hashes = set()
    unique_photos = []

    for rel_path in photos:
        abs_path = os.path.join(r"d:\NAC\wev", rel_path.replace("/", "\\"))
        if os.path.exists(abs_path):
            with open(abs_path, "rb") as fp:
                file_hash = hashlib.md5(fp.read()).hexdigest()
            
            if file_hash not in seen_hashes:
                seen_hashes.add(file_hash)
                unique_photos.append(rel_path)
            else:
                print(f"Purged exact duplicate file: {rel_path}")

    print(f"Deduplication complete! Reduced from {len(photos)} to {len(unique_photos)} 100% unique photos!")

    with open(r"d:\NAC\wev\assets\data\group_stream_photos.json", "w") as f:
        json.dump(unique_photos, f, indent=2)

if __name__ == "__main__":
    fast_deduplicate()
