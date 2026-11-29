import psutil
import time
import logging
import os

# اگر کارت گرافیک NVIDIA داری از این استفاده کن
try:
    import GPUtil
    HAS_NVIDIA = True
except ImportError:
    HAS_NVIDIA = False

class HardwareMonitor:
    def __init__(self, cpu_temp_limit=85, gpu_temp_limit=85):
        self.cpu_temp_limit = cpu_temp_limit
        self.gpu_temp_limit = gpu_temp_limit

    def get_cpu_temp(self):
        """دریافت دمای CPU (در ویندوز کمی چالش‌برانگیز است)"""
        try:
            # در ویندوز دسترسی مستقیم به دمای CPU سخت است، 
            # معمولاً از WMI استفاده می‌شود. فعلاً یک شبیه‌ساز یا متد استاندارد:
            temps = psutil.sensors_temperatures()
            if 'coretemp' in temps:
                return temps['coretemp'][0].current
            return 50.0  # مقدار فرضی اگر دسترسی مستقیم نباشد
        except:
            return 50.0

    def get_gpu_temp(self):
        """دریافت دمای GPU"""
        if HAS_NVIDIA:
            try:
                gpus = GPUtil.getGPUs()
                if gpus:
                    return gpus[0].temperature
            except:
                pass
        return 50.0 # مقدار پیش‌فرض

    def check_thermal_alert(self, cpu_temp, gpu_temp):
        """هشدار در صورت بالا رفتن دما"""
        if cpu_temp > self.cpu_temp_limit:
            print(f"⚠️  [THERMAL ALERT] CPU is too HOT! ({cpu_temp}°C)")
            logging.warning(f"🔥 CPU Temperature Critical: {cpu_temp}°C")
            # اینجا می‌تونیم صدا هم پخش کنیم (بعداً اضافه می‌کنیم)
            
        if gpu_temp > self.gpu_temp_limit:
            print(f"⚠️  [THERMAL ALERT] GPU is too HOT! ({gpu_temp}°C)")
            logging.warning(f"🔥 GPU Temperature Critical: {gpu_temp}°C")

    def monitor_loop(self):
        print("\n[!] Hardware Monitor is running in background...")
        logging.info("📊 [MONITOR] Hardware monitoring started.")
        try:
            while True:
                cpu_t = self.get_cpu_temp()
                gpu_t = self.get_gpu_temp()
                
                # چاپ وضعیت در کنسول برای تست
                print(f"🌡️  CPU: {cpu_t}°C | GPU: {gpu_t}°C", end='\r')
                
                self.check_thermal_alert(cpu_t, gpu_t)
                time.sleep(2) # هر ۲ ثانیه چک کن
        except KeyboardInterrupt:
            print("\n[!] Monitoring stopped.")

if __name__ == "__main__":
    monitor = HardwareMonitor()
    monitor.monitor_loop()
  
