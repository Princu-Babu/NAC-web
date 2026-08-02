import instaloader
import os
import shutil

events = {
    'triund': 'triund',
    'devipindi': 'devipindi',
    'patnitop': 'patnitop',
    'bhaderwah': 'bhaderwah',
    'bir_billing': 'bir_billing',
    'kashmir': 'kashmir'
}

base_dir = r"d:\NAC\wev\assets\images\events"

for folder in events.values():
    os.makedirs(os.path.join(base_dir, folder), exist_ok=True)

L = instaloader.Instaloader(download_videos=False, download_comments=False, save_metadata=False, compress_json=False)

def identify_event(caption):
    if not caption:
        return None
    caption_lower = caption.lower()
    
    if 'triund' in caption_lower:
        return 'triund'
    elif 'devipindi' in caption_lower:
        return 'devipindi'
    elif 'patnitop' in caption_lower or 'nathatop' in caption_lower or 'plantation' in caption_lower:
        return 'patnitop'
    elif 'bhaderwah' in caption_lower or 'snow trip' in caption_lower:
        return 'bhaderwah'
    elif 'bir billing' in caption_lower or 'bir' in caption_lower and 'billing' in caption_lower:
        return 'bir_billing'
    elif 'kashmir' in caption_lower or 'sonamarg' in caption_lower:
        return 'kashmir'
    return None

try:
    profile = instaloader.Profile.from_username(L.context, 'nac_iitjmu')
    
    for post in profile.get_posts():
        event = identify_event(post.caption)
        if event:
            print(f"Found {event} post: {post.shortcode}")
            target_dir = os.path.join(base_dir, event)
            L.dirname_pattern = target_dir
            
            # Instaloader will download to target_dir. 
            L.download_post(post, target=target_dir)
            
except Exception as e:
    print(f"Error: {e}")
