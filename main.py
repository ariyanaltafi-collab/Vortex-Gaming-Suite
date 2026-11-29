import os
import subprocess
import logging
from optimizer_tool import GameOptimizer
from network_tool import NetworkStabilizer
from disk_cleaner import DiskCleaner

# تنظیمات لاگ
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler("vortex_suite.log"), logging.StreamHandler()]
)

class VortexLauncher:
    def __init__(self):
        # لیست بازی‌ها: نام نمایشی و مسیر فایل .exe
        # تو می‌تونی اینجا بازی‌های خودت رو اضافه کنی
        self.games = {
            "1": {"name": "Minecraft", "path": "C:\\Path\\To\\Minecraft.exe"},
            "2": {"name": "Valorant", "path": "C:\\Riot Games\\Riot Client\\RiotClientServices.exe"},
            "3": {"name": "CS2", "path": "C:\\Program Files (x86)\\Steam\\steamapps\\common\\Counter-Strike Global Offensive\\game\\bin\\win64\\cs2.exe"},
            "4": {"name": "Custom Game", "path": ""} # برای تست خودت
        }

    def show_launcher(self):
        print("\n" + "="*42)
        print(" ✨  VORTEX GAMING SUITE  ✨ ")
        print("="*42)
        print(" 🎮 SELECT YOUR GAME TO BOOST:")
        for key, game in self.games.items():
            print(f"  [{key}] {game['name']}")
        print("-" * 42)
        print("  [S] System Maintenance (Clean Only)")
        print("  [X] Exit")
        print("="*42)

    def launch_game_workflow(self, game_key):
        game = self.games.get(game_key)
        if not game or not game['path']:
            print("❌ Error: Game path not configured!")
            return

        print(f"\n🌀 [VORTEX] Preparing the vortex for {game['name']}...")

        # ۱. پاکسازی دیسک
        cleaner = DiskCleaner()
        cleaner.run()

        # ۲. پایدارسازی شبکه
        net = NetworkStabilizer()
        # اینجا می‌تونیم برنامه‌های مزاحم رو هم پاس بدیم
        net.kill_internet_hogs()

        # ۳. بهینه‌سازی FPS
        print(f"🚀 [VORTEX] Boosting performance for {game['name']}...")
        optimizer = GameOptimizer(os.path.basename(game['path']), ["chrome.exe", "discord.exe"])
        # در اینجا ما فقط اولویت رو بالا می‌بریم و بازی رو اجرا می‌کنیم
        # برای اینکه برنامه منتظر بسته شدن بازی نمونه، از Popen استفاده می‌کنیم
        try:
            # اول اولویت رو ست می‌کنیم (این بخش نیاز به دسترسی ادمین داره)
            # در یک نسخه پیشرفته‌تر، باید پردازش بازی را پیدا و اولویتش را بالا ببریم
            subprocess.Popen(game['path'])
            logging.info(f"✅ [VORTEX] {game['name']} launched successfully!")
            
            # حالا در پس‌زمینه منتظر می‌مونیم تا بازی بالا بیاد و اولویتش رو بالا ببریم
            time.sleep(10) 
            optimizer.run() # اجرای حلقه مانیتورینگ
            
        except Exception as e:
            logging.error(f"❌ Failed to launch game: {e}")

    def run(self):
        while True:
            self.show_launcher()
            choice = input("Selection: ").strip().upper()

            if choice in self.games:
                self.launch_game_workflow(choice)
            elif choice == "S":
                cleaner = DiskCleaner()
                cleaner.run()
            elif choice == "X":
                print("Vortex shutting down. See you in the game! ✌️")
                break
            else:
                print("❌ Invalid selection!")

if __name__ == "__main__":
    launcher = VortexLauncher()
    launcher.run()
  
