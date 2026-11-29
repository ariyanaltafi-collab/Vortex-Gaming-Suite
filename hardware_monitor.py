import psutil
import time
import logging
import os
import sys
from typing import Tuple

# تلاش برای وارد کردن کتابخانه‌های پیشرفته ویندوز
try:
    import wmi
    HAS_WMI = True
except ImportError:
    HAS_WMI = False

try:
    import GPUtil
    HAS_NVIDIA = True
except ImportError:
    HAS_NVIDIA = False

class HardwareMonitor:
    def __init__(self, cpu_temp_limit: float = 85.0, gpu_temp_limit: float = 85.0):
        self.cpu_temp_limit = cpu_temp_limit
        self.gpu_temp_limit = gpu_temp_limit
        self.wmi_client = wmi.WMI() if HAS_WMI else None
        
        # برای ذخیره تاریخچه دما جهت تحلیل روند (Trend Analysis)
        self.cpu_history = []
        self.gpu_history = []

    def get_cpu_temp(self) -> float:
        """دریافت دمای CPU با استفاده از پروتکل WMI در ویندوز"""
        if HAS_WMI:
            try:
                # استفاده از WMI برای خواندن دمای هسته‌ها در ویندوز
                temperature_info = self.wmi_client.MSAcpi_ThermalZoneTemperature()
                if temperature_info:
                    # دمای WMI به صورت کلوین (Kelvin) است و باید تبدیل شود
                    # فرمول: (Kelvin * 10) - 2731.5
                    temp = (temperature_info[0].CurrentTemperature / 10.0) - 273.15
                    return round(temp, 1)
            except Exception as e:
                logging.debug(f"WMI Temp read failed: {e}")
        
        # Fallback: اگر WMI کار نکرد، از psutil استفاده کن (در لینوکس یا سیستم‌های خاص)
        try:
            temps = psutil.sensors_temperatures()
            if 'coretemp' in temps:
                return temps['coretemp'][0].current
        except:
            pass
            
        return 50.0  # مقدار امن پیش‌فرض

    def get_gpu_temp(self) -> float:
        """دریافت دمای GPU با استفاده از GPUtil"""
        if HAS_NVIDIA:
            try:
                gpus = GPUtil.getGPUs()
                if gpus:
                    return gpus[0].temperature
            except Exception as e:
                logging.error(f"GPU Read Error: {e}")
        return 50.0

    def _analyze_trend(self, history: list) -> bool:
        """تحلیل روند: اگر دما با سرعت زیادی در حال افزایش باشد، هشدار بده"""
        if len(history) < 3:
            return False
        # اگر دمای ۳ بار اخیر مدام بالاتر رفته باشه -> خطر نزدیکه!
        return history[-1] > history[-2] > history[-3]

    def check_thermal_alert(self, cpu_temp: float, gpu_temp: float):
        """سیستم هشدار هوشمند با تحلیل روند (Trend Analysis)"""
        
        # ثبت در تاریخچه
        self.cpu_history.append(cpu_temp)
        self.gpu_history.append(gpu_temp)
        if len(self.cpu_history) > 10: self.cpu_history.pop(0) # محدود کردن حافظه

        # ۱. چک کردن دمای بحرانی (Critical)
        if cpu_temp > self.cpu_temp_limit or gpu_temp > self.gpu_temp_limit:
            print(f"\n🚨 [CRITICAL TEMPERATURE] !!! 🚨")
            logging.critical(f"🔥 HARDWARE OVERHEAT: CPU {cpu_temp}°C | GPU {gpu_temp}°C")
            # اینجا می‌تونیم دستور بدیم فن‌ها با سرعت Max بچرخند (اگر در دسترس باشه)

        # ۲. چک کردن روند صعودی سریع (Predictive Alert)
        elif self._analyze_trend(self.cpu_history):
            print(f"\n⚠️ [WARNING] Temperature is rising rapidly! Watch out...")
            logging.warning("📈 Thermal trend is spiking upward!")

    def monitor_loop(self):
        """حلقه اصلی مانیتورینگ برای استفاده در Thread"""
        logging.info("📊 [MONITOR] Hardware monitoring loop activated.")
        try:
            while True:
                cpu_t = self.get_cpu_temp()
                gpu_t = self.get_gpu_temp()
                
                # نمایش وضعیت در کنسول به صورت تک خطی (Professional look)
                sys.stdout.write(f"\r🌡️  CPU: {cpu_t}°C | GPU: {gpu_t}°C | Status: {'🔥' if cpu_t > self.cpu_temp_limit else '✅'}")
                sys.stdout.flush()
                
                self.check_thermal_alert(cpu_t, gpu_t)
                time.sleep(2)
        except Exception as e:
            logging.error(f"❌ [MONITOR] Loop error: {e}")
