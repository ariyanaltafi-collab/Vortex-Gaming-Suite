import os
import shutil
import logging

class DiskCleaner:
    def __init__(self):
        # مسیرهای اصلی فایل‌های موقت در ویندوز
        self.temp_paths = [
            os.environ.get('TEMP'), # Temp کاربر
            os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Temp'), # Temp ویندوز
            os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Prefetch') # Prefetch
        ]

    def clean_path(self, path):
        """پاک کردن محتویات یک پوشه مشخص"""
        if not path or not os.path.exists(path):
            return 0

        files_deleted = 0
        for item in os.listdir(path):
            item_path = os.path.join(path, item)
            try:
                if os.path.isfile(item_path) or os.path.islink(item_path):
                    os.unlink(item_path) # حذف فایل
                    files_deleted += 1
                elif os.path.isdir(item_path):
                    shutil.rmtree(item_path) # حذف پوشه
                    files_deleted += 1
            except Exception as e:
                # برخی فایل‌ها چون توسط سیستم در حال استفاده هستن پاک نمیشن
                # این طبیعیه و نباید خطا بدی، فقط ردشون کن
                pass
        return files_deleted

    def run(self):
        print("\n[!] Starting System Deep Clean...")
        logging.info("🧹 [CLEANER] Deep cleaning process started.")
        
        total_cleaned = 0
        for path in self.temp_paths:
            logging.info(f"🔍 [CLEANER] Cleaning: {path}")
            count = self.clean_path(path)
            total_cleaned += count
            print(f"   -> Removed {count} items from {path}")

        print(f"\n✅ [DONE] Total items cleared: {total_cleaned}")
        logging.info(f"🧹 [CLEANER] Cleanup finished. Total items: {total_cleaned}")
        print("Your system is now lighter and ready for gaming! 🚀")
      
