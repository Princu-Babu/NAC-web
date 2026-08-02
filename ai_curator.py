import os, glob, shutil, json
from PIL import Image, ImageStat

RAW_TRIPS_DIR = r"D:\NAC\wev\assets\images\raw_trips"
WEV_DIR = r"D:\NAC\wev"
CURATED_DIR = r"D:\NAC\wev\assets\images\curated"

os.makedirs(CURATED_DIR, exist_ok=True)

def score_photo(path):
    try:
        with Image.open(path) as img:
            w, h = img.size
            if w < 800 or h < 500: # Exclude low res / thumbnails
                return None
            aspect = w / h
            # Color variance / richness
            stat_c = ImageStat.Stat(img.convert('RGB'))
            color_richness = sum(stat_c.stddev) / 3.0
            # Detail / Sharpness via Grayscale variance
            stat_g = ImageStat.Stat(img.convert('L'))
            sharpness = stat_g.var[0] ** 0.5
            size_mb = os.path.getsize(path) / (1024 * 1024)
            
            # Group / Landscape orientation multiplier
            orientation_weight = 1.5 if (1.25 <= aspect <= 1.85) else 0.9
            
            # Combined AI Quality Score
            score = ( (w * h / 1e6) * 1.5 + color_richness * 1.8 + sharpness * 2.2 + size_mb * 2.5 ) * orientation_weight
            return {
                "score": round(score, 2),
                "path": path,
                "width": w,
                "height": h,
                "aspect": round(aspect, 2),
                "filename": os.path.basename(path)
            }
    except Exception:
        return None

# Find all JPGs in Kashmir and Devi Pindi
all_files = glob.glob(os.path.join(RAW_TRIPS_DIR, "**", "*.JPG"), recursive=True) + \
            glob.glob(os.path.join(RAW_TRIPS_DIR, "**", "*.jpg"), recursive=True) + \
            glob.glob(os.path.join(RAW_TRIPS_DIR, "**", "*.jpeg"), recursive=True)

print(f"Analyzing {len(all_files)} total raw expedition photos...")
results = [r for r in (score_photo(f) for f in all_files) if r is not None]
results.sort(key=lambda x: x["score"], reverse=True)

print(f"Scored {len(results)} high-quality candidate images.")

# Pick top 20 Kashmir and top 20 Devi Pindi
kashmir_pics = [r for r in results if "kashmir" in r["path"].lower()][:20]
devipindi_pics = [r for r in results if "devi" in r["path"].lower()][:20]

curated_catalog = []

for idx, pic in enumerate(kashmir_pics):
    dst_name = f"kashmir_top_{idx+1}.jpg"
    dst_path = os.path.join(CURATED_DIR, dst_name)
    shutil.copy2(pic["path"], dst_path)
    curated_catalog.append({
        "id": f"kashmir-{idx+1}",
        "trip": "Kashmir Expedition",
        "path": f"assets/images/curated/{dst_name}",
        "score": pic["score"],
        "width": pic["width"],
        "height": pic["height"]
    })

for idx, pic in enumerate(devipindi_pics):
    dst_name = f"devipindi_top_{idx+1}.jpg"
    dst_path = os.path.join(CURATED_DIR, dst_name)
    shutil.copy2(pic["path"], dst_path)
    curated_catalog.append({
        "id": f"devipindi-{idx+1}",
        "trip": "Devi Pindi Sacred Canyon Trek",
        "path": f"assets/images/curated/{dst_name}",
        "score": pic["score"],
        "width": pic["width"],
        "height": pic["height"]
    })

with open(r"D:\NAC\wev\assets\data\curated_photos.json", "w") as f:
    json.dump(curated_catalog, f, indent=2)

print(f"Successfully curated top {len(curated_catalog)} genuine expedition photos!")
