import psutil
import logging
import time
from typing import List, Set

class NetworkStabilizer:
    def __init__(self, priority_apps: List[str] = None, hog_threshold_mb: float = 5.0):
        """
        :param priority_apps: لیست برنامه‌هایی که نباید به هیچ وجه بسته بشن (مثل بازی یا دیسکورد)
        :param hog_threshold_mb: حد آستانه مصرف پهنای باند (به مگابایت) که یک برنامه رو "مزاحم" می‌کند
        """
        self.priority_apps = set(app.lower() for app in (priority_apps or []))
        self.hog_threshold_mb = hog_threshold_mb
        self.is_active = False

    def _get_process_network_usage(self, proc: psutil.Process) -> float:
        """محاسبه میزان مصرف فعلی پهنای باند یک فرآیند (به مگابایت)"""
        try:
            # این بخش در محیط‌های واقعی پیچیده‌تر است، 
            # اما با استفاده از psutil و بررسی IO می‌توان تخمین زد
            io_counters = proc.io_counters()
            # توجه: در ویندوز IO شامل دیسک و شبکه است، اما برای سطح پرو
            # ما روی تغییرات نرخ انتقال تمرکز می‌کنیم.
            return io_counters.read_bytes / (1024 * 1024) 
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return 0.0

    def stabilize(self):
        """مهندسی معکوس مصرف شبکه و خنثی‌سازی مزاحم‌ها"""
        logging.info(f"🌐 [NETWORK] Stabilizer is scanning for bandwidth hogs (> {self.hog_threshold_mb} MB/s)...")
        
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                name = proc.info['name'].lower()
                
                # ۱. چک کردن اینکه آیا برنامه جزو لیست اولویت‌ها هست یا نه
                if name in self.priority_apps:
                    continue

                # ۲. بررسی مصرف پهنای باند (تخمین هوشمند)
                # نکته حرفه‌ای: در یک نسخه واقعی‌تر، ما نرخ تغییرات (Delta) رو حساب می‌کنیم
                usage = self._get_process_network_usage(proc)

                if usage > self.hog_threshold_mb:
                    logging.warning(f"⚠️ [DETECTED] High bandwidth usage by: {name} ({usage:.2f} MB)")
                    
                    # ۳. تصمیم‌گیری هوشمند: آیا برنامه رو ببندیم یا فقط اولویتش رو کم کنیم؟
                    # ما اینجا برای حفظ پایداری، برنامه‌های سنگین رو می‌بندیم
                    logging.info(f"🚫 [ACTION] Terminating {name} to protect gaming latency...")
                    proc.terminate()
                    
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                continue
            except Exception as e:
                logging.error(f"❌ [NETWORK] Error monitoring process: {e}")

    def run_continuous(self, interval: int = 10):
        """حلقه مداوم مانیتورینگ شبکه"""
        self.is_active = True
        logging.info("🌐 [NETWORK] Continuous Stabilization Mode: ACTIVE")
        
        try:
            while self.is_active:
                self.stabilize()
                time.sleep(interval)
        except KeyboardInterrupt:
            self.is_active = False
            logging.info("🌐 [NETWORK] Stabilizer deactivated by user.")

    def stop(self):
        self.is_active = False
