import sys
import json
import time
from datetime import datetime, timedelta
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
    QPushButton, QTextEdit, QLabel, QStyleFactory, QTabWidget, QGridLayout,
    QScrollArea, QMenuBar, QMenu, QFileDialog, QMessageBox, QLineEdit,
    QProgressBar, QSpinBox
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QIcon, QPalette, QColor, QFont
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import numpy as np
from pathlib import Path
from pygame import mixer

class GraphWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.figure, self.ax = plt.subplots(figsize=(4, 3))
        self.canvas = FigureCanvas(self.figure)
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        self.setLayout(layout)

    def update_graph(self, dates, cycles, title, lang):
        self.ax.clear()
        self.ax.plot(dates, cycles, marker='o', color='#005A9E', linewidth=2)
        self.ax.set_title(title, fontsize=12, color='#000000')
        self.ax.set_xlabel('Date' if lang == 'en' else 'تاریخ' if lang == 'fa' else '日期' if lang == 'zh' else 'Дата', fontsize=10, color='#000000')
        self.ax.set_ylabel('Cycles Completed' if lang == 'en' else 'چرخه‌های تکمیل‌شده' if lang == 'fa' else '完成周期' if lang == 'zh' else 'Завершённые циклы', fontsize=10, color='#000000')
        self.ax.grid(True, linestyle='--', alpha=0.7)
        self.ax.tick_params(axis='x', rotation=45)
        self.canvas.draw()

class PomodoroTimerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pomodoro Timer")
        self.setGeometry(100, 100, 1200, 800)
        self.setWindowIcon(QIcon('icon.ico'))

        self.current_lang = 'en'
        self.current_theme = 'Windows11'
        self.sessions = []
        self.is_running = False
        self.is_work = True
        self.time_left = 25 * 60
        self.work_duration = 25
        self.break_duration = 5
        self.cycle_count = 0
        self.current_date = datetime.now().strftime("%Y-%m-%d")
        self.load_sessions()
        mixer.init()

        self.texts = {
            'en': {
                'title': 'Pomodoro Timer',
                'start_button': 'Start',
                'pause_button': 'Pause',
                'reset_button': 'Reset',
                'work_label': 'Work Time (min):',
                'break_label': 'Break Time (min):',
                'timer_label': 'Time Left:',
                'status_label': 'Status:',
                'cycle_label': 'Cycles Completed:',
                'overview_tab': 'Overview',
                'sessions_tab': 'Session History',
                'settings_tab': 'Settings',
                'clear_sessions': 'Clear Sessions',
                'save_sessions': 'Save Sessions to File',
                'status_idle': 'Ready to start Pomodoro session...',
                'status_work': 'Work session in progress...',
                'status_break': 'Break session in progress...',
                'status_paused': 'Session paused at {time}',
                'status_completed': 'Cycle {cycle} completed at {time}',
                'table_date': 'Date',
                'table_cycles': 'Cycles',
                'table_duration': 'Total Duration (min)',
                'theme_label': 'Theme:',
                'language_label': 'Language:',
                'apply': 'Apply',
                'file_menu': 'File',
                'exit_action': 'Exit',
                'about': 'About',
                'about_text': 'Pomodoro Timer\nVersion 1.0\nDeveloped by Hamid Yarali\nGitHub: https://github.com/HamidYaraliOfficial\nInstagram: https://www.instagram.com/hamidyaraliofficial\nTelegram: @Hamid_Yarali',
                'overview_title': 'Pomodoro Statistics',
                'sound_label': 'Enable Sound Notifications:',
                'yes': 'Yes',
                'no': 'No'
            },
            'fa': {
                'title': 'تایمر پومودورو',
                'start_button': 'شروع',
                'pause_button': 'توقف',
                'reset_button': 'بازنشانی',
                'work_label': 'زمان کار (دقیقه):',
                'break_label': 'زمان استراحت (دقیقه):',
                'timer_label': 'زمان باقی‌مانده:',
                'status_label': 'وضعیت:',
                'cycle_label': 'چرخه‌های تکمیل‌شده:',
                'overview_tab': 'نمای کلی',
                'sessions_tab': 'تاریخچه جلسات',
                'settings_tab': 'تنظیمات',
                'clear_sessions': 'پاک کردن جلسات',
                'save_sessions': 'ذخیره جلسات در فایل',
                'status_idle': 'آماده شروع جلسه پومودورو...',
                'status_work': 'جلسه کاری در حال انجام...',
                'status_break': 'جلسه استراحت در حال انجام...',
                'status_paused': 'جلسه در {time} متوقف شد',
                'status_completed': 'چرخه {cycle} در {time} تکمیل شد',
                'table_date': 'تاریخ',
                'table_cycles': 'چرخه‌ها',
                'table_duration': 'مدت کل (دقیقه)',
                'theme_label': 'تم:',
                'language_label': 'زبان:',
                'apply': 'اعمال',
                'file_menu': 'فایل',
                'exit_action': 'خروج',
                'about': 'درباره',
                'about_text': 'تایمر پومودورو\nنسخه ۱.۰\nتوسعه‌یافته توسط حمید یارعلی\nگیت‌هاب: https://github.com/HamidYaraliOfficial\nاینستاگرام: https://www.instagram.com/hamidyaraliofficial\nتلگرام: @Hamid_Yarali',
                'overview_title': 'آمار پومودورو',
                'sound_label': 'فعال‌سازی اعلان‌های صوتی:',
                'yes': 'بله',
                'no': 'خیر'
            },
            'zh': {
                'title': '番茄计时器',
                'start_button': '开始',
                'pause_button': '暂停',
                'reset_button': '重置',
                'work_label': '工作时间（分钟）：',
                'break_label': '休息时间（分钟）：',
                'timer_label': '剩余时间：',
                'status_label': '状态：',
                'cycle_label': '已完成周期：',
                'overview_tab': '概览',
                'sessions_tab': '会话历史',
                'settings_tab': '设置',
                'clear_sessions': '清除会话',
                'save_sessions': '将会话保存到文件',
                'status_idle': '准备开始番茄会话...',
                'status_work': '工作会话进行中...',
                'status_break': '休息会话进行中...',
                'status_paused': '会话在 {time} 暂停',
                'status_completed': '周期 {cycle} 在 {time} 完成',
                'table_date': '日期',
                'table_cycles': '周期',
                'table_duration': '总时长（分钟）',
                'theme_label': '主题：',
                'language_label': '语言：',
                'apply': '应用',
                'file_menu': '文件',
                'exit_action': '退出',
                'about': '关于',
                'about_text': '番茄计时器\n版本 1.0\n由 Hamid Yarali 开发\nGitHub: https://github.com/HamidYaraliOfficial\nInstagram: https://www.instagram.com/hamidyaraliofficial\nTelegram: @Hamid_Yarali',
                'overview_title': '番茄统计',
                'sound_label': '启用声音通知：',
                'yes': '是',
                'no': '否'
            },
            'ru': {
                'title': 'Таймер Помодоро',
                'start_button': 'Начать',
                'pause_button': 'Пауза',
                'reset_button': 'Сброс',
                'work_label': 'Время работы (мин):',
                'break_label': 'Время перерыва (мин):',
                'timer_label': 'Оставшееся время:',
                'status_label': 'Статус:',
                'cycle_label': 'Завершённые циклы:',
                'overview_tab': 'Обзор',
                'sessions_tab': 'История сессий',
                'settings_tab': 'Настройки',
                'clear_sessions': 'Очистить сессии',
                'save_sessions': 'Сохранить сессии в файл',
                'status_idle': 'Готово к началу сессии Помодоро...',
                'status_work': 'Рабочая сессия в процессе...',
                'status_break': 'Сессия перерыва в процессе...',
                'status_paused': 'Сессия приостановлена в {time}',
                'status_completed': 'Цикл {cycle} завершён в {time}',
                'table_date': 'Дата',
                'table_cycles': 'Циклы',
                'table_duration': 'Общая длительность (мин)',
                'theme_label': 'Тема:',
                'language_label': 'Язык:',
                'apply': 'Применить',
                'file_menu': 'Файл',
                'exit_action': 'Выход',
                'about': 'О программе',
                'about_text': 'Таймер Помодоро\nВерсия 1.0\nРазработано Hamid Yarali\nGitHub: https://github.com/HamidYaraliOfficial\nInstagram: https://www.instagram.com/hamidyaraliofficial\nTelegram: @Hamid_Yarali',
                'overview_title': 'Статистика Помодоро',
                'sound_label': 'Включить звуковые уведомления:',
                'yes': 'Да',
                'no': 'Нет'
            }
        }

        self.themes = {
            'Windows11': {
                'background': QColor(243, 243, 243),
                'text': QColor(0, 0, 0),
                'button': QColor(225, 225, 225),
                'button_text': QColor(0, 0, 0),
                'button_hover': QColor(200, 200, 200),
                'accent': QColor(0, 90, 158),
                'border': QColor(180, 180, 180),
                'header': QColor(230, 230, 230),
                'progress': QColor(0, 90, 158),
                'warning': QColor(255, 204, 204)
            },
            'Dark': {
                'background': QColor(32, 32, 32),
                'text': QColor(230, 230, 230),
                'button': QColor(50, 50, 50),
                'button_text': QColor(230, 230, 230),
                'button_hover': QColor(70, 70, 70),
                'accent': QColor(0, 120, 212),
                'border': QColor(80, 80, 80),
                'header': QColor(40, 40, 40),
                'progress': QColor(0, 120, 212),
                'warning': QColor(100, 50, 50)
            },
            'Light': {
                'background': QColor(255, 255, 255),
                'text': QColor(0, 0, 0),
                'button': QColor(240, 240, 240),
                'button_text': QColor(0, 0, 0),
                'button_hover': QColor(220, 220, 220),
                'accent': QColor(0, 120, 212),
                'border': QColor(200, 200, 200),
                'header': QColor(245, 245, 245),
                'progress': QColor(0, 120, 212),
                'warning': QColor(255, 204, 204)
            },
            'Red': {
                'background': QColor(255, 235, 235),
                'text': QColor(80, 0, 0),
                'button': QColor(255, 200, 200),
                'button_text': QColor(80, 0, 0),
                'button_hover': QColor(255, 180, 180),
                'accent': QColor(200, 0, 0),
                'border': QColor(220, 150, 150),
                'header': QColor(255, 220, 220),
                'progress': QColor(200, 0, 0),
                'warning': QColor(255, 150, 150)
            },
            'Blue': {
                'background': QColor(235, 245, 255),
                'text': QColor(0, 0, 80),
                'button': QColor(200, 220, 255),
                'button_text': QColor(0, 0, 80),
                'button_hover': QColor(180, 200, 255),
                'accent': QColor(0, 0, 200),
                'border': QColor(150, 180, 220),
                'header': QColor(220, 235, 255),
                'progress': QColor(0, 0, 200),
                'warning': QColor(150, 200, 255)
            }
        }

        self.sound_enabled = True
        self.init_ui()
        self.apply_theme(self.current_theme)
        self.update_texts()

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)

    def init_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(15)

        self.menu_bar = QMenuBar()
        self.file_menu = QMenu(self.texts['en']['file_menu'])
        self.exit_action = self.file_menu.addAction(self.texts['en']['exit_action'])
        self.exit_action.triggered.connect(self.close)
        self.about_action = self.file_menu.addAction(self.texts['en']['about'])
        self.about_action.triggered.connect(self.show_about)
        self.menu_bar.addMenu(self.file_menu)
        self.main_layout.addWidget(self.menu_bar)

        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid rgba(0, 0, 0, 0.1);
                border-radius: 8px;
                background: rgba(255, 255, 255, 0.95);
            }
            QTabBar::tab {
                padding: 10px 20px;
                margin-right: 5px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                background: rgba(0, 0, 0, 0.05);
                color: black;
            }
            QTabBar::tab:selected {
                background: rgba(0, 90, 158, 0.3);
                font-weight: bold;
                color: black;
            }
        """)
        self.main_layout.addWidget(self.tabs)

        self.overview_tab = QWidget()
        self.overview_layout = QVBoxLayout(self.overview_tab)
        self.overview_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.overview_layout.setSpacing(10)

        self.timer_label = QLabel()
        self.timer_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        self.timer_display = QLabel("25:00")
        self.timer_display.setFont(QFont("Segoe UI", 48, QFont.Weight.Bold))
        self.timer_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.timer_progress = QProgressBar()
        self.timer_progress.setFixedHeight(40)
        self.timer_progress.setStyleSheet("""
            QProgressBar {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
            QProgressBar::chunk {
                background-color: #005A9E;
                border-radius: 6px;
            }
        """)
        self.status_label = QLabel()
        self.status_label.setFont(QFont("Segoe UI", 12))
        self.cycle_label = QLabel()
        self.cycle_label.setFont(QFont("Segoe UI", 12))
        self.graph = GraphWidget()

        self.button_layout = QHBoxLayout()
        self.start_button = QPushButton()
        self.start_button.setFixedHeight(40)
        self.start_button.setFont(QFont("Segoe UI", 12))
        self.start_button.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(0, 90, 158, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(0, 90, 158, 1.0);
            }
        """)
        self.start_button.clicked.connect(self.start_pause_timer)
        self.reset_button = QPushButton()
        self.reset_button.setFixedHeight(40)
        self.reset_button.setFont(QFont("Segoe UI", 12))
        self.reset_button.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(200, 0, 0, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(200, 0, 0, 1.0);
            }
        """)
        self.reset_button.clicked.connect(self.reset_timer)
        self.button_layout.addWidget(self.start_button)
        self.button_layout.addWidget(self.reset_button)

        self.overview_layout.addWidget(self.timer_label)
        self.overview_layout.addWidget(self.timer_display)
        self.overview_layout.addWidget(self.timer_progress)
        self.overview_layout.addWidget(self.status_label)
        self.overview_layout.addWidget(self.cycle_label)
        self.overview_layout.addLayout(self.button_layout)
        self.overview_layout.addWidget(self.graph)

        self.sessions_tab = QWidget()
        self.sessions_layout = QVBoxLayout(self.sessions_tab)
        self.sessions_scroll = QScrollArea()
        self.sessions_scroll.setWidgetResizable(True)
        self.sessions_content = QWidget()
        self.sessions_grid = QGridLayout(self.sessions_content)
        self.sessions_grid.setSpacing(10)
        self.sessions_scroll.setWidget(self.sessions_content)
        self.sessions_scroll.setStyleSheet("""
            QScrollArea {
                border: 1px solid rgba(0, 0, 0, 0.1);
                border-radius: 8px;
                background: rgba(255, 255, 255, 0.95);
            }
        """)
        self.clear_sessions_btn = QPushButton()
        self.clear_sessions_btn.setFixedHeight(40)
        self.clear_sessions_btn.setFont(QFont("Segoe UI", 12))
        self.clear_sessions_btn.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(200, 0, 0, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(200, 0, 0, 1.0);
            }
        """)
        self.clear_sessions_btn.clicked.connect(self.clear_sessions)
        self.save_sessions_btn = QPushButton()
        self.save_sessions_btn.setFixedHeight(40)
        self.save_sessions_btn.setFont(QFont("Segoe UI", 12))
        self.save_sessions_btn.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(0, 90, 158, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(0, 90, 158, 1.0);
            }
        """)
        self.save_sessions_btn.clicked.connect(self.save_sessions_to_file)
        self.sessions_layout.addWidget(self.sessions_scroll)
        self.sessions_layout.addWidget(self.clear_sessions_btn)
        self.sessions_layout.addWidget(self.save_sessions_btn)

        self.settings_tab = QWidget()
        self.settings_layout = QVBoxLayout(self.settings_tab)
        self.settings_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.settings_layout.setSpacing(10)

        self.work_label = QLabel()
        self.work_label.setFont(QFont("Segoe UI", 12))
        self.work_input = QSpinBox()
        self.work_input.setRange(1, 60)
        self.work_input.setValue(self.work_duration)
        self.work_input.setFixedHeight(40)
        self.work_input.setStyleSheet("""
            QSpinBox {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
        """)
        self.break_label = QLabel()
        self.break_label.setFont(QFont("Segoe UI", 12))
        self.break_input = QSpinBox()
        self.break_input.setRange(1, 30)
        self.break_input.setValue(self.break_duration)
        self.break_input.setFixedHeight(40)
        self.break_input.setStyleSheet("""
            QSpinBox {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
        """)
        self.sound_label = QLabel()
        self.sound_label.setFont(QFont("Segoe UI", 12))
        self.sound_combo = QComboBox()
        self.sound_combo.addItems([self.texts['en']['yes'], self.texts['en']['no']])
        self.sound_combo.setFixedHeight(40)
        self.sound_combo.setStyleSheet("""
            QComboBox {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
            QComboBox::drop-down {
                border: none;
            }
        """)
        self.sound_combo.currentIndexChanged.connect(self.toggle_sound)
        self.theme_label = QLabel()
        self.theme_label.setFont(QFont("Segoe UI", 12))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(['Windows11', 'Dark', 'Light', 'Red', 'Blue'])
        self.theme_combo.setFixedHeight(40)
        self.theme_combo.setStyleSheet("""
            QComboBox {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
            QComboBox::drop-down {
                border: none;
            }
        """)
        self.theme_combo.currentIndexChanged.connect(self.change_theme)
        self.language_label = QLabel()
        self.language_label.setFont(QFont("Segoe UI", 12))
        self.language_combo = QComboBox()
        self.language_combo.addItems(['English', 'فارسی', '中文', 'Русский'])
        self.language_combo.setFixedHeight(40)
        self.language_combo.setStyleSheet("""
            QComboBox {
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
            QComboBox::drop-down {
                border: none;
            }
        """)
        self.language_combo.currentIndexChanged.connect(self.change_language)
        self.apply_btn = QPushButton()
        self.apply_btn.setFixedHeight(40)
        self.apply_btn.setFont(QFont("Segoe UI", 12))
        self.apply_btn.setStyleSheet("""
            QPushButton {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.1);
                background: rgba(0, 90, 158, 0.8);
                color: white;
            }
            QPushButton:hover {
                background: rgba(0, 90, 158, 1.0);
            }
        """)
        self.apply_btn.clicked.connect(self.apply_settings)

        self.settings_layout.addWidget(self.work_label)
        self.settings_layout.addWidget(self.work_input)
        self.settings_layout.addWidget(self.break_label)
        self.settings_layout.addWidget(self.break_input)
        self.settings_layout.addWidget(self.sound_label)
        self.settings_layout.addWidget(self.sound_combo)
        self.settings_layout.addWidget(self.theme_label)
        self.settings_layout.addWidget(self.theme_combo)
        self.settings_layout.addWidget(self.language_label)
        self.settings_layout.addWidget(self.language_combo)
        self.settings_layout.addWidget(self.apply_btn)
        self.settings_layout.addStretch()

        self.tabs.addTab(self.overview_tab, self.texts['en']['overview_tab'])
        self.tabs.addTab(self.sessions_tab, self.texts['en']['sessions_tab'])
        self.tabs.addTab(self.settings_tab, self.texts['en']['settings_tab'])

        self.status_text = QTextEdit()
        self.status_text.setReadOnly(True)
        self.status_text.setFixedHeight(100)
        self.status_text.setStyleSheet("""
            QTextEdit {
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid rgba(0, 0, 0, 0.2);
                background: rgba(255, 255, 255, 0.95);
                color: black;
            }
        """)
        self.overview_layout.addWidget(self.status_text)

        self.update_sessions_ui()
        self.update_texts()
        self.update_timer_display()

    def apply_theme(self, theme_name):
        palette = QPalette()
        theme = self.themes.get(theme_name, self.themes['Windows11'])
        palette.setColor(QPalette.ColorRole.Window, theme['background'])
        palette.setColor(QPalette.ColorRole.WindowText, theme['text'])
        palette.setColor(QPalette.ColorRole.Button, theme['button'])
        palette.setColor(QPalette.ColorRole.ButtonText, theme['button_text'])
        palette.setColor(QPalette.ColorRole.Highlight, theme['accent'])
        palette.setColor(QPalette.ColorRole.Base, theme['background'])
        palette.setColor(QPalette.ColorRole.AlternateBase, theme['header'])
        palette.setColor(QPalette.ColorRole.Text, theme['text'])
        self.setPalette(palette)
        self.setStyle(QStyleFactory.create('WindowsVista' if theme_name == 'Windows11' else 'Fusion'))
        self.timer_progress.setStyleSheet(f"""
            QProgressBar {{
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid {theme['border'].name()};
                background: {theme['background'].name()};
                color: {theme['text'].name()};
            }}
            QProgressBar::chunk {{
                background-color: {theme['progress'].name()};
                border-radius: 6px;
            }}
        """)
        self.status_text.setStyleSheet(f"""
            QTextEdit {{
                border-radius: 8px;
                font-size: 14px;
                border: 1px solid {theme['border'].name()};
                background: {theme['background'].name()};
                color: {theme['text'].name()};
            }}
        """)
        self.work_input.setStyleSheet(f"""
            QSpinBox {{
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid {theme['border'].name()};
                background: {theme['background'].name()};
                color: {theme['text'].name()};
            }}
        """)
        self.break_input.setStyleSheet(f"""
            QSpinBox {{
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid {theme['border'].name()};
                background: {theme['background'].name()};
                color: {theme['text'].name()};
            }}
        """)
        self.sound_combo.setStyleSheet(f"""
            QComboBox {{
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid {theme['border'].name()};
                background: {theme['background'].name()};
                color: {theme['text'].name()};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
        """)
        self.theme_combo.setStyleSheet(f"""
            QComboBox {{
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid {theme['border'].name()};
                background: {theme['background'].name()};
                color: {theme['text'].name()};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
        """)
        self.language_combo.setStyleSheet(f"""
            QComboBox {{
                border-radius: 8px;
                padding: 8px;
                font-size: 14px;
                border: 1px solid {theme['border'].name()};
                background: {theme['background'].name()};
                color: {theme['text'].name()};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
        """)
        self.sessions_scroll.setStyleSheet(f"""
            QScrollArea {{
                border: 1px solid {theme['border'].name()};
                border-radius: 8px;
                background: {theme['background'].name()};
            }}
        """)

    def update_texts(self):
        lang = self.current_lang
        self.setWindowTitle(self.texts[lang]['title'])
        self.timer_label.setText(self.texts[lang]['timer_label'])
        self.status_label.setText(f"{self.texts[lang]['status_label']} {self.texts[lang]['status_idle']}")
        self.cycle_label.setText(f"{self.texts[lang]['cycle_label']} {self.cycle_count}")
        self.start_button.setText(self.texts[lang]['start_button'] if not self.is_running else self.texts[lang]['pause_button'])
        self.reset_button.setText(self.texts[lang]['reset_button'])
        self.work_label.setText(self.texts[lang]['work_label'])
        self.break_label.setText(self.texts[lang]['break_label'])
        self.sound_label.setText(self.texts[lang]['sound_label'])
        self.theme_label.setText(self.texts[lang]['theme_label'])
        self.language_label.setText(self.texts[lang]['language_label'])
        self.apply_btn.setText(self.texts[lang]['apply'])
        self.clear_sessions_btn.setText(self.texts[lang]['clear_sessions'])
        self.save_sessions_btn.setText(self.texts[lang]['save_sessions'])
        self.file_menu.setTitle(self.texts[lang]['file_menu'])
        self.exit_action.setText(self.texts[lang]['exit_action'])
        self.about_action.setText(self.texts[lang]['about'])
        self.status_text.setText(self.texts[lang]['status_idle'])

        self.tabs.setTabText(0, self.texts[lang]['overview_tab'])
        self.tabs.setTabText(1, self.texts[lang]['sessions_tab'])
        self.tabs.setTabText(2, self.texts[lang]['settings_tab'])

        alignment = Qt.AlignmentFlag.AlignRight if lang == 'fa' else Qt.AlignmentFlag.AlignLeft
        self.timer_label.setAlignment(alignment)
        self.status_label.setAlignment(alignment)
        self.cycle_label.setAlignment(alignment)
        self.work_label.setAlignment(alignment)
        self.break_label.setAlignment(alignment)
        self.sound_label.setAlignment(alignment)
        self.theme_label.setAlignment(alignment)
        self.language_label.setAlignment(alignment)
        self.status_text.setAlignment(alignment)

        self.sound_combo.clear()
        self.sound_combo.addItems([self.texts[lang]['yes'], self.texts[lang]['no']])
        self.sound_combo.setCurrentIndex(0 if self.sound_enabled else 1)

        self.update_sessions_ui()
        self.update_graph()

    def change_language(self, index):
        langs = ['en', 'fa', 'zh', 'ru']
        self.current_lang = langs[index]
        self.update_texts()

    def change_theme(self, index):
        themes = ['Windows11', 'Dark', 'Light', 'Red', 'Blue']
        self.current_theme = themes[index]
        self.apply_theme(self.current_theme)

    def toggle_sound(self, index):
        self.sound_enabled = (index == 0)

    def apply_settings(self):
        self.work_duration = self.work_input.value()
        self.break_duration = self.break_input.value()
        self.time_left = self.work_duration * 60 if self.is_work else self.break_duration * 60
        self.update_timer_display()
        self.update_texts()
        self.apply_theme(self.current_theme)

    def show_about(self):
        QMessageBox.information(self, self.texts[self.current_lang]['about'], 
                               self.texts[self.current_lang]['about_text'])

    def start_pause_timer(self):
        if not self.is_running:
            self.is_running = True
            self.timer.start(1000)
            self.start_button.setText(self.texts[self.current_lang]['pause_button'])
            self.status_text.setText(self.texts[self.current_lang]['status_work' if self.is_work else 'status_break'])
        else:
            self.is_running = False
            self.timer.stop()
            self.start_button.setText(self.texts[self.current_lang]['start_button'])
            self.status_text.setText(self.texts[self.current_lang]['status_paused'].format(
                time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    def reset_timer(self):
        self.is_running = False
        self.timer.stop()
        self.is_work = True
        self.time_left = self.work_duration * 60
        self.cycle_count = 0
        self.update_timer_display()
        self.start_button.setText(self.texts[self.current_lang]['start_button'])
        self.status_text.setText(self.texts[self.current_lang]['status_idle'])
        self.cycle_label.setText(f"{self.texts[self.current_lang]['cycle_label']} {self.cycle_count}")

    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 1
            self.update_timer_display()
        else:
            if self.sound_enabled:
                try:
                    mixer.Sound('notification.wav').play()
                except:
                    QMessageBox.warning(self, "Sound Error", "Notification sound file (notification.wav) not found.")
            if self.is_work:
                self.cycle_count += 1
                self.is_work = False
                self.time_left = self.break_duration * 60
                self.status_text.setText(self.texts[self.current_lang]['status_completed'].format(
                    cycle=self.cycle_count, time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                self.update_session()
            else:
                self.is_work = True
                self.time_left = self.work_duration * 60
                self.status_text.setText(self.texts[self.current_lang]['status_work'])
            self.update_timer_display()
            self.cycle_label.setText(f"{self.texts[self.current_lang]['cycle_label']} {self.cycle_count}")

    def update_timer_display(self):
        minutes = self.time_left // 60
        seconds = self.time_left % 60
        self.timer_display.setText(f"{minutes:02d}:{seconds:02d}")
        total_time = self.work_duration * 60 if self.is_work else self.break_duration * 60
        progress = int((1 - self.time_left / total_time) * 100) if total_time > 0 else 0
        self.timer_progress.setValue(progress)

    def update_session(self):
        current_date = datetime.now().strftime("%Y-%m-%d")
        duration = self.work_duration + self.break_duration
        found = False
        for session in self.sessions:
            if session['date'] == current_date:
                session['cycles'] += 1
                session['duration'] += duration
                found = True
                break
        if not found:
            self.sessions.append({
                'date': current_date,
                'cycles': 1,
                'duration': duration
            })
        self.save_sessions()
        self.update_sessions_ui()
        self.update_graph()

    def save_sessions(self):
        with open('pomodoro_sessions.json', 'w', encoding='utf-8') as f:
            json.dump(self.sessions, f, ensure_ascii=False, indent=4)

    def load_sessions(self):
        try:
            with open('pomodoro_sessions.json', 'r', encoding='utf-8') as f:
                self.sessions = json.load(f)
        except FileNotFoundError:
            self.sessions = []

    def save_sessions_to_file(self):
        file_path, _ = QFileDialog.getSaveFileName(self, self.texts[self.current_lang]['save_sessions'], "", "JSON Files (*.json)")
        if file_path:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.sessions, f, ensure_ascii=False, indent=4)
            self.status_text.setText(self.texts[self.current_lang]['status_completed'].format(
                cycle="Sessions", time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    def clear_sessions(self):
        self.sessions = []
        self.cycle_count = 0
        self.save_sessions()
        self.update_sessions_ui()
        self.update_graph()
        self.cycle_label.setText(f"{self.texts[self.current_lang]['cycle_label']} {self.cycle_count}")
        self.status_text.setText(self.texts[self.current_lang]['status_cleared'].format(
            time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    def update_sessions_ui(self):
        for i in reversed(range(self.sessions_grid.count())):
            self.sessions_grid.itemAt(i).widget().setParent(None)

        headers = [
            self.texts[self.current_lang]['table_date'],
            self.texts[self.current_lang]['table_cycles'],
            self.texts[self.current_lang]['table_duration']
        ]
        for col, header in enumerate(headers):
            label = QLabel(header)
            label.setStyleSheet("font-weight: bold; font-size: 14px; padding: 5px; color: black;")
            label.setAlignment(Qt.AlignmentFlag.AlignRight if self.current_lang == 'fa' else Qt.AlignmentFlag.AlignLeft)
            self.sessions_grid.addWidget(label, 0, col)

        for row, session in enumerate(self.sessions[-50:], 1):
            date_label = QLabel(session['date'])
            cycles_label = QLabel(str(session['cycles']))
            duration_label = QLabel(f"{session['duration']:.1f}")
            
            for label in [date_label, cycles_label, duration_label]:
                label.setStyleSheet("font-size: 12px; padding: 5px; border-bottom: 1px solid rgba(0, 0, 0, 0.1); color: black;")
                label.setWordWrap(True)
                label.setAlignment(Qt.AlignmentFlag.AlignRight if self.current_lang == 'fa' else Qt.AlignmentFlag.AlignLeft)
            
            self.sessions_grid.addWidget(date_label, row, 0)
            self.sessions_grid.addWidget(cycles_label, row, 1)
            self.sessions_grid.addWidget(duration_label, row, 2)

    def update_graph(self):
        dates = [session['date'] for session in self.sessions[-7:]]
        cycles = [session['cycles'] for session in self.sessions[-7:]]
        self.graph.update_graph(dates, cycles, self.texts[self.current_lang]['overview_title'], self.current_lang)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle('Windows')
    window = PomodoroTimerApp()
    window.show()
    sys.exit(app.exec())