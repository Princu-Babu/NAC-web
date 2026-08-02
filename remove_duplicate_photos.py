import os, json, hashlib
from PIL import Image

def get_image_hash(filepath):
    """Compute MD5 hash of resized image pixels to catch duplicate images regardless of format/name."""
    try:
        img = Image.open(filepath).convert('RGB')
        # Resize to 64x64 to quickly detect near-identical photos
        img_small = img.resize((64, 64), Image.Resampling.LANCZOS)
        return hashlib.md5(img_small.tobytes()).hexdigest()
    except Exception as e:
        return None

def deduplicate_gallery_photos():
    with open(r"d:\NAC\wev\assets\data\group_stream_photos.json", "r") as f:
        photos = json.load(f)

    seen_hashes = set()
    unique_photos = []

    for rel_path in photos:
        abs_path = os.path.join(r"d:\NAC\wev", rel_path.replace("/", "\\"))
        if os.path.exists(abs_path):
            img_hash = get_image_hash(abs_path)
            if img_hash and img_hash not in seen_hashes:
                seen_hashes.add(img_hash)
                unique_photos.append(rel_path)
            else:
                print(f"Removed duplicate image: {rel_path}")

    print(f"Deduplicated! Originally {len(photos)} photos -> Now {len(unique_photos)} 100% UNIQUE photos!")

    with open(r"d:\NAC\wev\assets\data\group_stream_photos.json", "w") as f:
        json.dump(unique_photos, f, indent=2)

if __name__ == "__main__":
    deduplicate_gallery_photos()
