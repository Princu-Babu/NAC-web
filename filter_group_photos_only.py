import os, glob
from PIL import Image

PHOTO_STREAM_DIR = r"d:\NAC\wev\assets\images\photo_stream"
MUST_HAVE_DIR = r"d:\NAC\wev\assets\images\must_have"
EVENTS_DIR = r"d:\NAC\wev\assets\images\events"

# Collect all must-have photos, event photos, and curated group photos
group_photos = []

# 1. Must-have group photos (guaranteed group / scenic)
must_haves = glob.glob(os.path.join(MUST_HAVE_DIR, "*.*"))
for f in must_haves:
    rel_path = f"assets/images/must_have/{os.path.basename(f)}"
    if rel_path not in group_photos:
        group_photos.append(rel_path)

# 2. Event group photos (genuine event photos)
for root, dirs, files in os.walk(EVENTS_DIR):
    for file in files:
        if file.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
            rel = os.path.relpath(os.path.join(root, file), r"d:\NAC\wev")
            rel_path = rel.replace("\\", "/")
            if rel_path not in group_photos and "team" not in rel_path:
                group_photos.append(rel_path)

# 3. Filter photos in photo_stream that are landscape aspect ratio (ratio > 1.2)
# Individual portraits usually have portrait aspect ratio (width/height < 1.0)
stream_files = glob.glob(os.path.join(PHOTO_STREAM_DIR, "*.*"))
for f in stream_files:
    try:
        img = Image.open(f)
        w, h = img.size
        ratio = w / h
        # Group photos and scenic vistas are predominantly landscape (aspect ratio >= 1.2)
        if ratio >= 1.15 and os.path.getsize(f) > 500000:
            rel_path = f"assets/images/photo_stream/{os.path.basename(f)}"
            if rel_path not in group_photos:
                group_photos.append(rel_path)
    except Exception as e:
        pass

print(f"Filtered {len(group_photos)} genuine group & scenic landscape photos for the gallery!")

import json
with open(r"d:\NAC\wev\assets\data\group_stream_photos.json", "w") as f:
    json.dump(group_photos, f, indent=2)
