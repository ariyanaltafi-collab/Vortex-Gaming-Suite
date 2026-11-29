import psutil
import logging
import time

class NetworkStabilizer:
    def __init__(self, priority_apps=None, hog_apps=None):
        # برنامه‌هایی که نباید بسته بشن (مثل خودِ بازی یا دیسکورد اگر می‌خوای چت کنی)
        self.priority_apps = priority_apps if priority_apps else []
        # برنامه‌هایی که مصرف اینترنت بالایی دارن و مزاحمن (مثل کروم، تورنت و...)
        self.hog_apps = hog_apps if hog_apps else ["chrome.exe", "brave.exe", "firefox.exe", "utorrent.exe", "steam.exe"] 
        # نکته: steam رو معمولاً لیست مزاحم نمی‌ذاریم چون خود بازی‌ها ازش دانلود میشن، 
        # اما اگه بخواییم سخت‌گیر باشیم می‌تونیم بذاریمش.

    def kill_internet_hogs(self):
        """بستن برنامه‌هایی که پهنای باند رو می‌بلعن"""
        logging.info("🌐 [NETWORK] Scanning for bandwidth hogs...")
        killed_count = 0
        
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                name = proc.info['name'].lower()
                # اگر برنامه جزو لیست مزاحم‌ها بود و جزو لیست اولویت‌دار نبود
                if name in self.hog_apps and name not in self.priority_apps:
                    logging.info(f"🚫 [BLOCKING] Closing {name} to save bandwidth...")
                    proc.terminate()
                    killed_count += 1
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        
        return killed_count

    def run(self):
        print("\n[!] Network Stabilizer is ACTIVE.")
        print("[!] Monitoring for high-bandwidth background apps...")
        logging.info("🌐 [NETWORK] Stabilizer started.")
        
        try:
            while True:
                # هر ۱۰ ثانیه یکبار چک میکنه ببینه برنامه مزاحمی باز شده یا نه
                killed = self.kill_internet_hogs()
                if killed > 0:
                    logging.info(f"✅ [SUCCESS] {killed} bandwidth hogs were neutralized.")
                
                time.sleep(10) 
        except KeyboardInterrupt:
            logging.info("🌐 [NETWORK] Stabilizer stopped by user.")
            print("\n[!] Stabilizer deactivated. Happy gaming! 🎮")
          
