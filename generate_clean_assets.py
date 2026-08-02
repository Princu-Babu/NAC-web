import os, glob, shutil, random

RAW_TRIPS = r"D:\NAC\wev\assets\images\raw_trips"
MUST_HAVE = r"D:\NAC\wev\assets\images\must_have"
EVENTS_DIR = r"D:\NAC\wev\assets\images\events"
CLEAN_DIR = r"D:\NAC\wev\assets\images\photo_stream"

os.makedirs(CLEAN_DIR, exist_ok=True)

# 1. Gather all genuine photos from raw trips & must have
raw_kashmir = glob.glob(os.path.join(RAW_TRIPS, "Kashmir", "**", "*.JPG"), recursive=True) + \
              glob.glob(os.path.join(RAW_TRIPS, "Kashmir", "**", "*.jpg"), recursive=True)

raw_devi = glob.glob(os.path.join(RAW_TRIPS, "Devi_Pindi", "**", "*.JPG"), recursive=True) + \
           glob.glob(os.path.join(RAW_TRIPS, "Devi_Pindi", "**", "*.jpg"), recursive=True)

must_haves = glob.glob(os.path.join(MUST_HAVE, "*.*"))

print(f"Found {len(raw_kashmir)} raw Kashmir photos, {len(raw_devi)} raw Devi Pindi photos, {len(must_haves)} must-have photos.")

# Select 30 top Kashmir, 25 top Devi Pindi, and all must haves
# Filter by size > 1MB (to get high-res original photos)
kashmir_valid = [f for f in raw_kashmir if os.path.getsize(f) > 1000000]
devi_valid = [f for f in raw_devi if os.path.getsize(f) > 1000000]

selected_kashmir = random.sample(kashmir_valid, min(30, len(kashmir_valid)))
selected_devi = random.sample(devi_valid, min(25, len(devi_valid)))

stream_photos = []

# Add must haves first
for f in must_haves:
    dst_name = f"must_have_{os.path.basename(f)}"
    dst_path = os.path.join(CLEAN_DIR, dst_name)
    shutil.copy2(f, dst_path)
    stream_photos.append(f"assets/images/photo_stream/{dst_name}")

# Add selected Kashmir
for idx, f in enumerate(selected_kashmir):
    dst_name = f"kashmir_real_{idx+1}.jpg"
    dst_path = os.path.join(CLEAN_DIR, dst_name)
    shutil.copy2(f, dst_path)
    stream_photos.append(f"assets/images/photo_stream/{dst_name}")

# Add selected Devi Pindi
for idx, f in enumerate(selected_devi):
    dst_name = f"devipindi_real_{idx+1}.jpg"
    dst_path = os.path.join(CLEAN_DIR, dst_name)
    shutil.copy2(f, dst_path)
    stream_photos.append(f"assets/images/photo_stream/{dst_name}")

# Shuffle photos randomly as requested by user ("add images randomly without having a dedicated album thing")
random.seed(42)
random.shuffle(stream_photos)

print(f"Created photo stream with {len(stream_photos)} genuine photos!")

with open(r"D:\NAC\wev\assets\data\stream_photos.json", "w") as f:
    import json
    json.dump(stream_photos, f, indent=2)
