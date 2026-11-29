import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QFrame, QGraphicsDropShadowEffect)
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QRect
from PyQt6.QtGui import QColor, QFont, QPalette

class ModernButton(QPushButton):
    """دکمه‌ای با استایل مدرن و انیمیشن هنگام هاور کردن"""
    def __init__(self, text, color="#3498db"):
        super().__init__(text)
        self.setMinimumHeight(50)
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                color: white;
                border-radius: 15px;
                font-size: 16px;
                font-weight: bold;
                border: none;
            }}
            QPushButton:hover {{
                background-color: white;
                color: {color};
                border: 2px solid {color};
            }}
            QPushButton:pressed {{
                background-color: #2c3e50;
            }}
        """)

class VortexProUI(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("VORTEX PRO | Gaming Engine")
        self.setFixedSize(900, 600)
        
        # تنظیم رنگ پس‌زمینه تیره و مدرن (Dark Mode Gradient-like)
        self.setStyleSheet("background-color: #0f172a;") 

        # ویجت اصلی
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QHBoxLayout(self.central_widget)

        # --- ۱. سایدبار (Sidebar) - مثل سایت‌های مدرن ---
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(220)
        self.sidebar.setStyleSheet("""
            QFrame {
                background-color: #1e293b;
                border-radius: 20px;
            }
        """)
        self.sidebar_layout = QVBoxLayout(self.sidebar)
        self.sidebar_layout.setContentsMargins(20, 30, 20, 30)

        # لوگو یا اسم برند در سایدبار
        self.brand_label = QLabel("VORTEX")
        self.brand_label.setStyleSheet("color: #38bdf8; font-size: 28px; font-weight: bold; margin-bottom: 30px;")
        self.brand_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sidebar_layout.addWidget(self.brand_label)

        # دکمه‌های سایدبار
        self.btn_dash = ModernButton("🏠 Dashboard", "#334155")
        self.btn_opt = ModernButton("🚀 Optimizer", "#334155")
        self.btn_net = ModernButton("🌐 Network", "#334155")
        self.btn_set = ModernButton("⚙️ Settings", "#334155")

        self.sidebar_layout.addWidget(self.btn_dash)
        self.sidebar_layout.addWidget(self.btn_opt)
        self.sidebar_layout.addWidget(self.btn_net)
        self.sidebar_layout.addWidget(self.btn_set)
        self.sidebar_layout.addStretch() # پر کردن فضای خالی پایین

        self.main_layout.addWidget(self.sidebar)

        # --- ۲. بخش اصلی (Main Content Area) ---
        self.content_area = QWidget()
        self.content_layout = QVBoxLayout(self.content_area)
        
        # هدر بخش اصلی
        self.header = QLabel("Welcome, Aryan! 👋")
        self.header.setStyleSheet("color: white; font-size: 32px; font-weight: bold; margin-bottom: 10px;")
        self.content_layout.addWidget(self.header)

        self.sub_header = QLabel("Your system is performing at 98% efficiency.")
        self.sub_header.setStyleSheet("color: #94a3b8; font-size: 16px; margin-bottom: 30px;")
        self.content_layout.addWidget(self.sub_header)

        # کارت‌های اطلاعاتی (Cards) - شبیه داشبورد سایت‌ها
        self.cards_layout = QHBoxLayout()
        
        self.cpu_card = self.create_card("CPU Temp", "42°C", "#ef4444")
        self.gpu_card = self.create_card("GPU Load", "12%", "#10b981")
        self.ram_card = self.create_card("RAM Usage", "4.2 GB", "#3b82f6")

        self.cards_layout.addWidget(self.cpu_card)
        self.cards_layout.addWidget(self.gpu_card)
        self.cards_layout.addWidget(self.ram_card)
        self.content_layout.addLayout(self.cards_layout)

        # بخش دکمه‌های اکشن بزرگ (Quick Actions)
        self.actions_layout = QVBoxLayout()
        self.actions_layout.setContentsMargins(0, 40, 0, 0)
        
        self.big_boost_btn = ModernButton("START ULTIMATE BOOST", "#0ea5e9")
        self.big_boost_btn.setMinimumHeight(70)
        self.actions_layout.addWidget(self.big_boost_btn)

        self.content_layout.addLayout(self.actions_layout)
        self.content_layout.addStretch()

        self.main_layout.addWidget(self.content_area)

    def create_card(self, title, value, color):
        """ایجاد کارت‌های مدرن با سایه و گوشه گرد"""
        card = QFrame()
        card.setMinimumHeight(140)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: #1e293b;
                border-radius: 20px;
                border-left: 5px solid {color};
            }}
        """)
        
        # اضافه کردن سایه به کارت (Shadow Effect)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(10)
        shadow.setColor(QColor(0, 0, 0, 150))
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        
        t_label = QLabel(title)
        t_label.setStyleSheet("color: #94a3b8; font-size: 14px; border: none; background: transparent;")
        
        v_label = QLabel(value)
        v_label.setStyleSheet(f"color: {color}; font-size: 28px; font-weight: bold; border: none; background: transparent;")
        
        layout.addWidget(t_label)
        layout.addWidget(v_label)
        return card

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VortexProUI()
    window.show()
    sys.exit(app.exec())
  
