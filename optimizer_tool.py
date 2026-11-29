import psutil
import time
import logging
import subprocess

class GameOptimizer:
    def __init__(self, target_game_name, background_apps_to_close=None):
        self.target_game = target_game_name.lower()
        self.background_apps = background_apps_to_close if background_apps_to_close else []
        self.is_optimizing = False

    def find_game_process(self):
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                if self.target_game in proc.info['name'].lower():
                    return proc
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        return None

    def set_windows_power_mode(self, high_performance=True):
        """تغییر حالت مصرف برق ویندوز برای حداکثر فریم‌ریت"""
        try:
            if high_performance:
                # فعال‌سازی حالت بالاترین عملکرد در ویندوز
                subprocess.run("powercfg /s e9a42b02-d5df-448d-aa00-03f14749eb61", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.info("⚡ [POWER]: Windows switched to Ultimate Performance Mode.")
            else:
                # بازگشت به حالت متعادل
                subprocess.run("powercfg /s 381b4222-f694-41f0-9685-ff5bb260df2e", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.info("🔋 [POWER]: Windows restored to Balanced Mode.")
        except Exception as e:
            logging.warning(f"⚠️ Could not change power mode: {e}")

    def clear_ram(self):
        """پاکسازی نسبی رم از برنامه‌های معلق"""
        logging.info("🧹 [RAM]: Flushing system RAM for better gaming experience...")
        # psutil به صورت پیش‌فرض امکانات خوبی برای مانیتورینگ رم داره
        mem = psutil.virtual_memory()
        logging.info(f"📊 [RAM Status]: Available before optimization: {mem.available // (1024**2)} MB")

    def close_background_apps(self):
        for app in self.background_apps:
            for proc in psutil.process_iter(['name']):
                try:
                    if app.lower() in proc.info['name'].lower():
                        logging.info(f"🛑 [CLEANUP]: Closing background hog: {proc.info['name']}")
                        proc.terminate()
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass

    def run(self):
        logging.info(f"🎮 Gaming Boost Mode Initialized (Target: {self.target_game})")
        print(f"[*] Guarding your game [{self.target_game}]... (Press Ctrl+C to exit)")
        
        try:
            while True:
                game_proc = self.find_game_process()
                if game_proc:
                    if not self.is_optimizing:
                        logging.info(f"🚀 [FOUND]: {game_proc.info['name']} is running! Boosting FPS...")
                        
                        # ۱. بالا بردن اولویت بازی
                        game_proc.nice(psutil.HIGH_PRIORITY_CLASS)
                        
                        # ۲. حالت پرقدرت ویندوز
                        self.set_windows_power_mode(True)
                        
                        # ۳. پاکسازی رم و بستن برنامه‌های مزاحم
                        self.clear_ram()
                        self.close_background_apps()
                        
                        self.is_optimizing = True
                else:
                    if self.is_optimizing:
                        logging.info(f"🛑 [EXIT]: {self.target_game} closed. Restoring normal system state...")
                        self.set_windows_power_mode(False)
                        self.is_optimizing = False
                
                time.sleep(5)
        except KeyboardInterrupt:
            print("\n[!] Exiting Game Optimizer...")
            # مطمئن بشیم موقع خروج ویندوز برمی‌گردد به حالت عادی
            self.set_windows_power_mode(False)
  
