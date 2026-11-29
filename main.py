import os
import subprocess
import logging
import time
import threading
from optimizer_tool import GameOptimizer
from network_tool import NetworkStabilizer
from disk_cleaner import DiskCleaner
from hardware_monitor import HardwareMonitor  # سیستم مانیتورینگ دما

# تنظیمات لاگ حرفه‌ای
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler("vortex_suite.log"), logging.StreamHandler()]
)

class VortexLauncher:
    def __init__(self):
        # لیست بازی‌ها: نام نمایشی و مسیر فایل .exe
        self.games = {
            "1": {"name": "Minecraft", "path": "C:\\Path\\To\\Minecraft.exe"},
            "2": {"name": "Valorant", "path": "C:\\Riot Games\\Riot Client\\RiotClientServices.exe"},
            "3": {"name": "CS2", "path": "C:\\Program Files (x86)\\Steam\\steamapps\\common\\Counter-Strike Global Offensive\\game\\bin\\win64\\cs2.exe"},
            "4": {"name": "Custom Game", "path": ""} # برای تست خودت
        }
        # مقداردهی مانیتور سخت‌افزار (اخطار در صورت رد شدن از دمای ۸۵ درجه)
        self.hw_monitor = HardwareMonitor(cpu_temp_limit=85, gpu_temp_limit=85)
        self.monitor_thread = None
        self.is_monitoring = False

    def start_background_monitoring(self):
        """اجرای مانیتورینگ در پس‌زمینه به صورت Thread جداگانه"""
        def monitor_task():
            self.is_monitoring = True
            while self.is_monitoring:
                cpu_t = self.hw_monitor.get_cpu_temp()
                gpu_t = self.hw_monitor.get_gpu_temp()
                
                # بررسی هشدار دما
                self.hw_monitor.check_thermal_alert(cpu_t, gpu_t)
                time.sleep(5) # هر ۵ ثانیه چک می‌کند

        self.monitor_thread = threading.Thread(target=monitor_task, daemon=True)
        self.monitor_thread.start()
        logging.info("📊 [VORTEX] Background hardware monitoring started.")

    def stop_background_monitoring(self):
        """متوقف کردن مانیتورینگ پس‌زمینه"""
        self.is_monitoring = False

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
        
        # اگر گزینه ۴ بود مسیر را بپرس
        if game_key == "4":
            game['path'] = input("Enter full path to game .exe: ").strip('"')
            game['name'] = "Custom Game"

        if not game or not game['path'] or not os.path.exists(game['path']):
            print("❌ Error: Game path not configured or file does not exist!")
            return

        print(f"\n🌀 [VORTEX] Preparing the vortex for {game['name']}...")

        # ۱. پاکسازی دیسک
        cleaner = DiskCleaner()
        cleaner.run()

        # ۲. پایدارسازی شبکه
        net = NetworkStabilizer()
        net.kill_internet_hogs()

        # ۳. شروع مانیتورینگ هوشمند دما در پس‌زمینه
        self.start_background_monitoring()

        # ۴. بهینه‌سازی FPS و اجرای بازی
        print(f"🚀 [VORTEX] Boosting performance & launching {game['name']}...")
        optimizer = GameOptimizer(os.path.basename(game['path']), ["chrome.exe", "discord.exe"])
        
        try:
            subprocess.Popen(game['path'])
            logging.info(f"✅ [VORTEX] {game['name']} launched successfully!")
            
            # منتظر ماندن و مدیریت اولویت بازی
            time.sleep(10) 
            optimizer.run() # حلقه مانیتورینگ بازی
            
        except Exception as e:
            logging.error(f"❌ Failed to launch game: {e}")
        finally:
            # وقتی بازی بسته شد، مانیتورینگ پس‌زمینه را هم خاموش می‌کنیم
            self.stop_background_monitoring()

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
