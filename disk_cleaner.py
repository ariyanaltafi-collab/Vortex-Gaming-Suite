import os
import shutil
import logging
import ctypes

class DiskCleaner:
    def __init__(self):
        # دریافت ایمن مسیرهای موقت ویندوز
        self.temp_paths = {
            "User Temp": os.environ.get('TEMP'),
            "Windows Temp": os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Temp'),
            "Prefetch": os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'Prefetch')
        }

    def _is_admin(self) -> bool:
        """بررسی اینکه آیا برنامه با دسترسی Administrator اجرا شده است یا خیر"""
        try:
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except:
            return False

    def _get_file_size(self, file_path: str) -> int:
        """محاسبه سایز فایل برای گزارش میزان فضای آزاد شده"""
        try:
            if os.path.isfile(file_path):
                return os.path.getsize(file_path)
            elif os.path.isdir(file_path):
                total_size = 0
                for dirpath, _, filenames in os.walk(file_path):
                    for f in filenames:
                        fp = os.path.join(dirpath, f)
                        if not os.path.islink(fp):
                            try:
                                total_size += os.path.getsize(fp)
                            except:
                                pass
                return total_size
        except:
            pass
        return 0

    def clean_path(self, path: str) -> tuple:
        """پاک کردن محتویات و محاسبه فضای آزاد شده (به مگابایت)"""
        if not path or not os.path.exists(path):
            return 0, 0.0

        files_deleted = 0
        bytes_freed = 0

        for item in os.listdir(path):
            item_path = os.path.join(path, item)
            try:
                # محاسبه حجم قبل از پاک کردن
                item_size = self._get_file_size(item_path)

                if os.path.isfile(item_path) or os.path.islink(item_path):
                    os.unlink(item_path)
                    files_deleted += 1
                    bytes_freed += item_size
                elif os.path.isdir(item_path):
                    shutil.rmtree(item_path)
                    files_deleted += 1
                    bytes_freed += item_size
            except Exception:
                # فایل‌هایی که در حال استفاده سیستم هستند رد می‌شوند
                pass

        megabytes_freed = bytes_freed / (1024 * 1024)
        return files_deleted, round(megabytes_freed, 2)

    def run(self):
        print("\n🧹 [VORTEX CLEANER] Initiating System Deep Clean...")
        logging.info("🧹 [CLEANER] Deep cleaning process started.")

        if not self._is_admin():
            print("⚠️ [WARNING] Not running as Administrator. Prefetch and Windows Temp might not fully clean!")
            logging.warning("🧹 [CLEANER] Low privileges detected. Some system files may be skipped.")

        total_cleaned_files = 0
        total_freed_mb = 0.0

        for name, path in self.temp_paths.items():
            if not path or not os.path.exists(path):
                continue
                
            logging.info(f"🔍 [CLEANER] Scanning {name}: {path}")
            print(f"   -> Cleaning {name}...")
            
            count, freed_mb = self.clean_path(path)
            total_cleaned_files += count
            total_freed_mb += freed_mb
            
            print(f"      [+] Removed {count} items | Freed {freed_mb} MB")

        print("-" * 50)
        print(f"✅ [DONE] Cleanup Finished!")
        print(f"   📊 Total Items Cleared: {total_cleaned_files}")
        print(f"   💾 Total Space Freed: {total_freed_mb:.2f} MB")
        print("   🚀 Your system is lighter and ready for gaming!")
        print("-" * 50)
        
        logging.info(f"🧹 [CLEANER] Completed. Items: {total_cleaned_files}, Freed: {total_freed_mb} MB")

if __name__ == "__main__":
    cleaner = DiskCleaner()
    cleaner.run()
