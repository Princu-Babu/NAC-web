import os
import time
from playwright.sync_api import sync_playwright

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

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={'width': 1280, 'height': 800})
        page = context.new_page()
        
        # We might face login wall.
        page.goto('https://www.instagram.com/nac_iitjmu/')
        page.wait_for_timeout(5000)
        
        # Close login modal if present
        try:
            page.locator("button:has-text('Not Now')").click(timeout=3000)
        except:
            pass
        
        posts = page.locator("a[href^='/p/']").element_handles()
        print(f"Found {len(posts)} posts initially.")
        
        for i in range(min(12, len(posts))): # Check first 12 posts
            print(f"Checking post {i}")
            posts = page.locator("a[href^='/p/']").element_handles()
            post = posts[i]
            post.click()
            page.wait_for_timeout(3000)
            
            # Get caption
            try:
                caption = page.locator("h1").first.text_content(timeout=2000)
            except:
                caption = ""
            
            event = identify_event(caption)
            if event:
                print(f"Match found for event: {event}")
                # take screenshot of the image element
                try:
                    img_loc = page.locator("article[role='presentation'] img").first
                    if img_loc.is_visible():
                        img_loc.screenshot(path=os.path.join(base_dir, event, f"{event}_{i}.png"))
                        print("Saved screenshot.")
                except Exception as e:
                    print(f"Could not save screenshot: {e}")
            
            # Close the post modal
            try:
                page.keyboard.press("Escape")
                page.wait_for_timeout(1000)
            except:
                pass

        browser.close()

if __name__ == '__main__':
    main()
