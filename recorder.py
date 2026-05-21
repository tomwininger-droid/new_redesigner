import os
import shutil
import time
from datetime import datetime
from playwright.sync_api import sync_playwright

def record_website(url, output_dir="recordings", duration=30):
    """
    מקליט וידאו של אתר עם גלילה חלקה וטבעית.
    """
    print(f"--- 📹 STARTING RECORDING: {url} ---")
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    with sync_playwright() as p:
        # הפעלת הדפדפן
        browser = p.chromium.launch(headless=True)
        
        # הגדרת הקלטת הוידאו
        context = browser.new_context(
            viewport={'width': 1280, 'height': 800},
            record_video_dir=output_dir,
            record_video_size={'width': 1280, 'height': 800}
        )
        
        page = context.new_page()
        
        try:
            print(f"   Navigating to {url}...")
            page.goto(url, wait_until="load", timeout=60000)
            time.sleep(4) # המתנה לטעינת אנימציות ופונטים
            
            print(f"   Recording for {duration} seconds with continuous natural scroll...")
            
            # לוגיקת גלילה טבעית ורציפה באמצעות JS
            page.evaluate("""
                async (duration) => {
                    const scrollHeight = document.body.scrollHeight;
                    const startTime = Date.now();
                    const endTime = startTime + (duration * 1000);
                    
                    // מהירות גלילה - פיקסלים לשנייה (מתכוונן)
                    const pixelsPerSecond = 180; 
                    
                    function smoothScroll() {
                        const now = Date.now();
                        if (now < endTime) {
                            window.scrollBy(0, pixelsPerSecond / 60); // 60 FPS approx
                            requestAnimationFrame(smoothScroll);
                        }
                    }
                    
                    smoothScroll();
                }
            """, duration)
            
            # המתנה לסיום ההקלטה בזמן ש-JS מריץ את הגלילה
            time.sleep(duration)
                
            video_path_raw = page.video.path()
            context.close()
            browser.close()
            
            # שינוי שם הקובץ לשם קריא
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"web_record_{timestamp}.webm"
            final_path = os.path.join(output_dir, filename)
            
            if os.path.exists(video_path_raw):
                shutil.move(video_path_raw, final_path)
                print(f"   ✅ SUCCESS: Video saved to {final_path}")
                return final_path
            
        except Exception as e:
            print(f"   ❌ FAILED: {e}")
            if 'browser' in locals(): browser.close()
    return None

if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "https://www.google.com"
    record_website(target)
