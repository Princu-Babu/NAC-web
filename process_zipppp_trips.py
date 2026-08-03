import os
import json
from pathlib import Path
from PIL import Image
import pillow_heif

# Register HEIF opener with Pillow
pillow_heif.register_heif_opener()

BASE_DIR = Path(__file__).parent
ZIPPPPP_DIR = BASE_DIR / "Zipppp"
OUTPUT_DIR = BASE_DIR / "assets" / "images" / "trips"

TRIP_CONFIG = {
    "bir": {
        "id": "bir",
        "title": "Bir Billing Paragliding Expedition",
        "folder_name": "bir",
        "location": "Bir Billing, Himachal Pradesh",
        "tag": "Air Sports & Ridge Trail",
        "badge": "2400m Launch",
        "description": "Autumn soaring above Kangra Valley, tandem paragliding, and ridge camping under Himachal skies.",
        "icon": "fa-wind"
    },
    "Devi Pindi": {
        "id": "devipindi",
        "title": "Devi Pindi Sacred Canyon Trek",
        "folder_name": "Devi Pindi",
        "location": "Reasi, Jammu & Kashmir",
        "tag": "River Gorge Trail",
        "badge": "Water Stream Trail",
        "description": "A mystical river canyon trail crossing natural rock gorges to reach the revered Devi Pindi shrine.",
        "icon": "fa-water"
    },
    "Kashmir": {
        "id": "kashmir",
        "title": "Kashmir Alpine Chapter",
        "folder_name": "Kashmir",
        "location": "Sonamarg & Zojila Pass, J&K",
        "tag": "Glacier Exploration",
        "badge": "3520m Pass",
        "description": "Snow-covered peaks at Zojila Pass, pristine alpine lakes, and unforgettable mountain camaraderie.",
        "icon": "fa-snowflake"
    }
}

def process_image(input_path: Path, output_web: Path, output_thumb: Path):
    try:
        output_web.parent.mkdir(parents=True, exist_ok=True)
        output_thumb.parent.mkdir(parents=True, exist_ok=True)
        
        with Image.open(input_path) as img:
            # Convert RGBA / P / HEIC to RGB
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            elif img.mode != "RGB":
                img = img.convert("RGB")
            
            # 1. Save Web Version (Max 1600px edge)
            web_img = img.copy()
            web_img.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
            web_img.save(output_web, "JPEG", quality=85, optimize=True)
            
            # 2. Save Thumbnail (Max 600px edge)
            thumb_img = img.copy()
            thumb_img.thumbnail((600, 600), Image.Resampling.LANCZOS)
            thumb_img.save(output_thumb, "JPEG", quality=80, optimize=True)
            
            print(f"Processed: {input_path.name} -> {output_web.name} & {output_thumb.name}")
            return True
    except Exception as e:
        print(f"Error processing {input_path}: {e}")
        return False

def main():
    trips_result = []
    
    for subfolder_name, config in TRIP_CONFIG.items():
        subfolder_path = ZIPPPPP_DIR / subfolder_name
        if not subfolder_path.exists():
            print(f"Directory not found: {subfolder_path}")
            continue
            
        trip_id = config["id"]
        trip_web_dir = OUTPUT_DIR / trip_id / "web"
        trip_thumb_dir = OUTPUT_DIR / trip_id / "thumb"
        
        trip_photos = []
        files = sorted(list(subfolder_path.iterdir()))
        
        photo_idx = 1
        for file in files:
            if file.is_dir() or file.name.startswith("."):
                continue
            
            ext = file.suffix.lower()
            if ext in [".jpg", ".jpeg", ".png", ".heic"]:
                clean_name = f"{trip_id}_{photo_idx:02d}.jpg"
                web_path = trip_web_dir / clean_name
                thumb_path = trip_thumb_dir / clean_name
                
                success = process_image(file, web_path, thumb_path)
                if success:
                    rel_web = f"assets/images/trips/{trip_id}/web/{clean_name}"
                    rel_thumb = f"assets/images/trips/{trip_id}/thumb/{clean_name}"
                    
                    trip_photos.append({
                        "id": f"{trip_id}_{photo_idx}",
                        "original_name": file.name,
                        "title": f"{config['title']} #{photo_idx}",
                        "caption": f"{config['title']} - {config['location']} (Photo {photo_idx})",
                        "web_url": rel_web,
                        "thumb_url": rel_thumb,
                        "category": trip_id
                    })
                    photo_idx += 1
        
        trip_entry = {
            **config,
            "photo_count": len(trip_photos),
            "cover_web": trip_photos[0]["web_url"] if trip_photos else "",
            "cover_thumb": trip_photos[0]["thumb_url"] if trip_photos else "",
            "photos": trip_photos
        }
        trips_result.append(trip_entry)
        print(f"\nCompleted trip: {config['title']} with {len(trip_photos)} photos.\n")

    # Output JSON metadata file
    json_path = OUTPUT_DIR / "trips_data.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(trips_result, f, indent=2)
    print(f"Saved trip metadata to: {json_path}")

if __name__ == "__main__":
    main()
