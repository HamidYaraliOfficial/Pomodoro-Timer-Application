# Pomodoro Timer Application

## English

### Overview
The **Pomodoro Timer** application is a sophisticated and user-friendly desktop tool developed using Python and PyQt6, designed to enhance productivity through the Pomodoro Technique (25 minutes of focused work followed by a 5-minute break). It features a modern interface with customizable themes and multilingual support, providing an intuitive experience for students and professionals to manage study or work sessions effectively. The application includes a timer, cycle tracking, session history, and statistical visualization.

### Features
- **Pomodoro Timer**: Configurable work (default 25 minutes) and break (default 5 minutes) durations with a progress bar and time display.
- **Cycle Tracking**: Counts completed Pomodoro cycles and logs them with timestamps.
- **Session History**: Records session details (date, cycles, total duration) and allows export to JSON.
- **Customizable Interface**: Supports multiple themes (Windows11, Dark, Light, Red, Blue) and languages (English, Persian, Chinese, Russian) with proper text alignment.
- **Sound Notifications**: Optional audio alerts for session completion (requires `notification.wav` file).
- **Statistics Visualization**: Displays a line graph of completed cycles over time using Matplotlib.
- **User-Friendly Design**: Modern interface with clear status updates, session management, and settings customization.

### Requirements
- Python 3.9 or higher
- PyQt6
- matplotlib
- numpy
- pygame (for sound notifications)

### Installation
1. Ensure Python 3.9+ is installed on your system.
2. Install the required packages:
   ```bash
   pip install PyQt6 matplotlib numpy pygame
   ```
3. Download the application source code from the repository.
4. (Optional) Place a `notification.wav` file in the same directory for sound notifications.
5. Run the application:
   ```bash
   python pomodoro_timer.py
   ```

### Usage
- **Overview Tab**: Start, pause, or reset the Pomodoro timer, view the current time left, cycle count, and a graph of recent session activity.
- **Session History Tab**: Review past sessions with details on date, cycles completed, and total duration. Clear or export session data.
- **Settings Tab**: Adjust work and break durations, enable/disable sound notifications, and customize language and theme.
- **Themes**: Choose from Windows11, Dark, Light, Red, or Blue themes for a personalized look.
- **Languages**: Switch between English, Persian, Chinese, and Russian, with right-to-left alignment for Persian.

### Contributing
Contributions are welcome! Feel free to submit issues or pull requests to improve the application.

### License
This project is licensed under the MIT License.

---

## فارسی

### بررسی اجمالی
برنامه **تایمر پومودورو** یک ابزار دسکتاپ پیشرفته و کاربرپسند است که با استفاده از پایتون و PyQt6 توسعه یافته و برای افزایش بهره‌وری از طریق تکنیک پومودورو (25 دقیقه کار متمرکز و 5 دقیقه استراحت) طراحی شده است. این برنامه دارای رابط کاربری مدرن با تم‌های قابل‌تنظیم و پشتیبانی از چند زبان است که تجربه‌ای بصری برای دانشجویان و حرفه‌ای‌ها در مدیریت جلسات مطالعه یا کار ارائه می‌دهد. این اپلیکیشن شامل تایمر، ردیابی چرخه‌ها، تاریخچه جلسات و نمایش آماری است.

### ویژگی‌ها
- **تایمر پومودورو**: مدت‌زمان کار (پیش‌فرض 25 دقیقه) و استراحت (پیش‌فرض 5 دقیقه) قابل‌تنظیم با نوار پیشرفت و نمایش زمان.
- **ردیابی چرخه‌ها**: شمارش چرخه‌های تکمیل‌شده پومودورو و ثبت آن‌ها با زمان‌بندی.
- **تاریخچه جلسات**: ثبت جزئیات جلسات (تاریخ، چرخه‌ها، مدت کل) و امکان صادرات به JSON.
- **رابط کاربری قابل‌تنظیم**: پشتیبانی از تم‌های متعدد (ویندوز ۱۱، تیره، روشن، قرمز، آبی) و زبان‌ها (انگلیسی، فارسی، چینی، روسی) با تراز متن مناسب.
- **اعلان‌های صوتی**: اعلان‌های صوتی اختیاری برای تکمیل جلسات (نیازمند فایل `notification.wav`).
- **نمایش آماری**: نمایش نمودار خطی از چرخه‌های تکمیل‌شده در طول زمان با استفاده از Matplotlib.
- **طراحی کاربرپسند**: رابط مدرن با به‌روزرسانی‌های وضعیت شفاف، مدیریت جلسات و شخصی‌سازی تنظیمات.

### پیش‌نیازها
- پایتون ۳.۹ یا بالاتر
- PyQt6
- matplotlib
- numpy
- pygame (برای اعلان‌های صوتی)

### نصب
۱. اطمینان حاصل کنید که پایتون ۳.۹ یا بالاتر روی سیستم شما نصب است.
۲. بسته‌های موردنیاز را نصب کنید:
   ```bash
   pip install PyQt6 matplotlib numpy pygame
   ```
۳. کد منبع برنامه را از مخزن دانلود کنید.
۴. (اختیاری) فایل `notification.wav` را در همان پوشه قرار دهید برای اعلان‌های صوتی.
۵. برنامه را اجرا کنید:
   ```bash
   python pomodoro_timer.py
   ```

### استفاده
- **تب نمای کلی**: شروع، توقف یا بازنشانی تایمر پومودورو، مشاهده زمان باقی‌مانده، تعداد چرخه‌ها و نمودار فعالیت جلسات اخیر.
- **تب تاریخچه جلسات**: بررسی جلسات گذشته با جزئیات تاریخ، چرخه‌های تکمیل‌شده و مدت کل. پاک کردن یا صادرات داده‌های جلسات.
- **تب تنظیمات**: تنظیم مدت‌زمان کار و استراحت، فعال/غیرفعال کردن اعلان‌های صوتی و شخصی‌سازی زبان و تم.
- **تم‌ها**: انتخاب از میان تم‌های ویندوز ۱۱، تیره، روشن، قرمز یا آبی برای ظاهری شخصی‌سازی‌شده.
- **زبان‌ها**: جابجایی بین انگلیسی، فارسی، چینی و روسی با تراز راست‌چین برای فارسی.

### مشارکت
از مشارکت استقبال می‌شود! لطفاً برای بهبود برنامه، مشکلات را گزارش دهید یا درخواست‌های pull ارسال کنید.

### مجوز
این پروژه تحت مجوز MIT منتشر شده است.

---

## 中文

### 概述
**番茄计时器**应用程序是一款先进且用户友好的桌面工具，使用Python和PyQt6开发，旨在通过番茄工作法（25分钟专注工作后5分钟休息）提高生产力。它拥有现代化的界面，支持可定制主题和多语言，为学生和专业人士提供直观的体验，有效管理学习或工作会话。该应用程序包括计时器、周期跟踪、会话历史和统计可视化。

### 功能
- **番茄计时器**：可配置的工作时间（默认25分钟）和休息时间（默认5分钟），带进度条和时间显示。
- **周期跟踪**：统计完成的番茄周期并记录时间戳。
- **会话历史**：记录会话详情（日期、周期数、总时长），并支持导出为JSON。
- **可定制界面**：支持多种主题（Windows11、暗色、亮色、红色、蓝色）和语言（英语、波斯语、汉语、俄语），并具有适当的文本对齐。
- **声音通知**：会话完成时可选的声音提醒（需提供`notification.wav`文件）。
- **统计可视化**：使用Matplotlib显示近期完成周期的折线图。
- **用户友好设计**：现代化界面，提供清晰的状态更新、会话管理和设置定制。

### 要求
- Python 3.9 或更高版本
- PyQt6
- matplotlib
- numpy
- pygame（用于声音通知）

### 安装
1. 确保系统中已安装Python 3.9或更高版本。
2. 安装所需包：
   ```bash
   pip install PyQt6 matplotlib numpy pygame
   ```
3. 从仓库下载应用程序源代码。
4. （可选）将`notification.wav`文件放置在同一目录下以启用声音通知。
5. 运行应用程序：
   ```bash
   python pomodoro_timer.py
   ```

### 使用方法
- **概览选项卡**：启动、暂停或重置番茄计时器，查看剩余时间、周期计数和近期会话活动的图表。
- **会话历史选项卡**：查看过去会话的详细信息，包括日期、完成的周期和总时长。支持清除或导出会话数据。
- **设置选项卡**：调整工作和休息时间，启用/禁用声音通知，并自定义语言和主题。
- **主题**：从Windows11、暗色、亮色、红色或蓝色主题中选择，打造个性化外观。
- **语言**：在英语、波斯语、汉语和俄语之间切换，支持波斯语的右对齐。

### 贡献
欢迎贡献！请提交问题或拉取请求以改进应用程序。

### 许可证
本项目采用MIT许可证。