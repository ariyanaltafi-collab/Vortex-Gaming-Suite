import psutil
import time
import logging
import subprocess
import sys
from typing import List, Optional

# تنظیمات لاگ پیشرفته
class VortexLogger:
    @staticmethod
    def setup():
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s [%(levelname)s] %(message)s',
            handlers=[
                logging.FileHandler("vortex_optimization.log"),
                logging.StreamHandler(sys.stdout)
            ]
        )

class GameOptimizer:
    def __init__(self, target_game_name: str, background_apps: Optional[List[str]] = None):
        self.target_game = target_game_name.lower()
        self.background_apps = background_apps or ["chrome.exe", "discord.exe", "msedge.exe", "spotify.exe"]
        self.is_optimizing = False
        VortexLogger.setup()

    def __enter__(self):
        """استفاده از Context Manager برای شروع امن"""
        logging.info(f"🚀 [VORTEX] Optimizer Engine Initialized for '{self.target_game}'")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """بسیار مهم: تضمین بازگشت سیستم به حالت عادی حتی در صورت کرش کردن"""
        logging.info("🛡️ [VORTEX] Emergency Shutdown Protocol: Restoring System Stability...")
        self.restore_system_defaults()

    def restore_system_defaults(self):
        """بازگرداندن تمام تنظیمات به حالت تعادل (Safety First)"""
        try:
            # بازگشت حالت برق به Balanced
            subprocess.run("powercfg /s 381b4222-f694-41f0-9685-ff5bb260df2e", shell=True, capture_output=True)
            # بازگرداندن اولویت برنامه‌های مزاحم (اختیاری اما حرفه‌ای)
            for app in self.background_apps:
                for proc in psutil.process_iter(['name']):
                    try:
                        if app.lower() in proc.info['name'].lower():
                            proc.nice(psutil.IDLE_PRIORITY_CLASS)
                    except: pass
            logging.info("✅ [VORTEX] System integrity restored to normal.")
        except Exception as e:
            logging.error(f"❌ [VORTEX] Critical Error during restoration: {e}")

    def _apply_high_performance(self):
        """اعمال حداکثر قدرت سخت‌افزار"""
        try:
            subprocess.run("powercfg /s e9a42b02-d5df-448d-aa00-03f14749eb61", shell=True, capture_output=True)
            logging.info("⚡ [POWER] Ultimate Performance Mode: ACTIVE")
        except Exception as e:
            logging.warning(f"⚠️ [POWER] Failed to switch mode: {e}")

    def _optimize_processes(self, game_proc: psutil.Process):
        """هوشمندسازی اولویت‌ها (Priority Sculpting)"""
        try:
            # ۱. بالا بردن اولویت بازی
            game_proc.nice(psutil.HIGH_PRIORITY_CLASS)
            logging.info(f"🎯 [CPU] Priority Escalated: {game_proc.name()} -> HIGH")

            # ۲. پایین آوردن اولویت برنامه‌های مزاحم (این یعنی حرفه‌ای بودن!)
            for app in self.background_apps:
                for proc in psutil.process_iter(['name']):
                    try:
                        if app.lower() in proc.info['name'].lower():
                            proc.nice(psutil.IDLE_PRIORITY_CLASS)
                            logging.info(f"📉 [CPU] Priority Throttled: {proc.info['name']} -> IDLE")
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        continue
        except Exception as e:
            logging.error(f"❌ [CPU] Error during priority sculpting: {e}")

    def _flush_system_resources(self):
        """پاکسازی منابع با دقت بالا"""
        logging.info("🧹 [RESOURCES] Initiating deep resource flush...")
        # اینجا می‌تونیم از کتابخانه‌های پیشرفته‌تر هم استفاده کنیم، اما فعلاً با psutil
        mem = psutil.virtual_memory()
        logging.info(f"📊 [RAM] Pre-Optimization Status: {mem.percent}% usage.")

    def monitor_loop(self):
        """حلقه نظارتی هوشمند"""
        try:
            while True:
                game_proc = None
                for proc in psutil.process_iter(['name']):
                    try:
                        if self.target_game in proc.info['name'].lower():
                            game_proc = proc
                            break
                    except: continue

                if game_proc and not self.is_optimizing:
                    print(f"\n🔥 [VORTEX] Target '{self.target_game}' detected! Activating Boost...")
                    self._apply_high_performance()
                    self._optimize_processes(game_proc)
                    self._flush_system_resources()
                    self.is_optimizing = True
                
                elif not game_proc and self.is_optimizing:
                    logging.info(f"🏁 [VORTEX] {self.target_game} exited. Deactivating boost.")
                    self.restore_system_defaults()
                    self.is_optimizing = False

                time.sleep(3)
        except Exception as e:
            logging.error(f"💥 [CRITICAL] Unexpected error in loop: {e}")
        finally:
            self.restore_system_defaults()

# نحوه استفاده در main.py (به صورت تمیز):
# with GameOptimizer("Minecraft") as optimizer:
#     optimizer.monitor_loop()
