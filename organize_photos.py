import os
import shutil
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

RAW_TRIPS_DIR = Path(r"D:\NAC\wev\assets\images\raw_trips")
EVENTS_DIR = Path(r"D:\NAC\wev\assets\images\events")
MUST_HAVE_DIR = Path(r"D:\NAC\wev\assets\images\must_have")
DATA_DIR = Path(r"D:\NAC\wev\assets\data")

DATA_DIR.mkdir(parents=True, exist_ok=True)
EVENTS_DIR.mkdir(parents=True, exist_ok=True)

def analyze_photo(file_path):
    try:
        size = file_path.stat().st_size
        if size < 500000: # Skip small files
            return None
        
        with Image.open(file_path) as img:
            width, height = img.size
            aspect = width / height
            
            # Widescreen / Landscape orientation is best for group photos
            orientation = "landscape" if aspect >= 1.15 else ("portrait" if aspect <= 0.85 else "square")
            
            # Group photos have higher detail, high resolution, larger file sizes
            # Prioritize landscape images with size > 1MB
            group_bias = 2.5 if orientation == "landscape" else 1.0
            score = ((width * height) / 1000000 + (size / 1000000) * 3) * group_bias
            
            return {
                "path": str(file_path),
                "filename": file_path.name,
                "width": width,
                "height": height,
                "size_mb": round(size / (1024*1024), 2),
                "orientation": orientation,
                "score": round(score, 2)
            }
    except Exception as e:
        return None

def process_trip(trip_name, source_folder, target_folder, max_photos=30):
    target_folder.mkdir(parents=True, exist_ok=True)
    files = list(Path(source_folder).rglob("*.JPG")) + list(Path(source_folder).rglob("*.jpg")) + list(Path(source_folder).rglob("*.jpeg")) + list(Path(source_folder).rglob("*.png"))
    
    print(f"[{trip_name}] Scanning {len(files)} photos for group & scenic shots...")
    
    with ThreadPoolExecutor(max_workers=8) as executor:
        results = list(executor.map(analyze_photo, files))
    
    valid = [r for r in results if r is not None]
    
    # Sort by score descending (high resolution, landscape group photos first)
    valid.sort(key=lambda x: x["score"], reverse=True)
    
    # Select top photos
    selected = valid[:max_photos]
    
    copied = []
    for idx, item in enumerate(selected):
        src = Path(item["path"])
        ext = src.suffix.lower()
        dst_name = f"{trip_name.lower().replace(' ', '_')}_{idx+1}{ext}"
        dst_path = target_folder / dst_name
        shutil.copy2(src, dst_path)
        
        tag = "Group Photo" if item["orientation"] == "landscape" and item["score"] > 25 else "Scenic Landscape"
        copied.append({
            "id": f"{trip_name.lower().replace(' ', '_')}-{idx+1}",
            "trip": trip_name,
            "filename": dst_name,
            "path": f"assets/images/events/{target_folder.name}/{dst_name}",
            "tag": tag,
            "width": item["width"],
            "height": item["height"],
            "score": item["score"],
            "category": target_folder.name
        })
    
    print(f"[{trip_name}] Selected & copied top {len(copied)} group/scenic photos to {target_folder}")
    return copied

def main():
    catalog = []
    
    # 1. Kashmir Chapter (30 photos)
    kashmir_path = RAW_TRIPS_DIR / "Kashmir"
    if kashmir_path.exists():
        catalog.extend(process_trip("Kashmir", kashmir_path, EVENTS_DIR / "kashmir", max_photos=30))
        
    # 2. Devi Pindi Trek (30 photos)
    devi_path = RAW_TRIPS_DIR / "Devi_Pindi"
    if devi_path.exists():
        catalog.extend(process_trip("Devi Pindi", devi_path, EVENTS_DIR / "devipindi", max_photos=30))
        
    # Add Must-Have group photos
    for idx, f in enumerate(MUST_HAVE_DIR.glob("*.*")):
        trip = "Bir Billing" if "bir" in f.name.lower() else "Kashmir"
        target_sub = EVENTS_DIR / ("bir_billing" if "bir" in f.name.lower() else "kashmir")
        shutil.copy2(f, target_sub / f.name)
        catalog.append({
            "id": f"must_have-{f.stem}",
            "trip": trip,
            "filename": f.name,
            "path": f"assets/images/events/{target_sub.name}/{f.name}",
            "tag": "Must Have Group Photo",
            "width": 1920,
            "height": 1080,
            "score": 100,
            "category": target_sub.name
        })
        
    # Save gallery catalog JSON
    with open(DATA_DIR / "gallery.json", "w") as out:
        json.dump(catalog, out, indent=2)
    print(f"\nTotal gallery catalog items created: {len(catalog)}")

if __name__ == "__main__":
    main()
