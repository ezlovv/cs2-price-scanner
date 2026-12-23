
CS2 Price Anomaly Scanner & 24/7 Monitor

🇷🇺 Русский | 🇬🇧 English

🇷🇺 Подробная инструкция для новичков (с нуля)

Асинхронный парсер и 24/7-монитор ценовых расхождений на скины CS2 между сторонними маркетплейсами и Steam Community Market.

Возможности

• Интерактивный запуск (MoonMarket.py): при старте скрипт сам предлагает выбрать язык и валюту (Россия / RUB или USA / USDT), режим работы (разовый скан или бесконечный мониторинг каждые 5 минут) и нужный минимальный множитель выгоды (например, x1.5 или x2.0).
• Автоопределение браузера и обход защиты: автоматически находит установленный браузер на ПК (Chrome, Edge, Яндекс Браузер) и собирает свежие данные в фоновом режиме без лишних файлов на диске.
• Верификация через Steam API и Telegram-уведомления: проверяет актуальную минимальную цену лота в Steam и отправляет готовые карточки находок в консоль и Telegram.

Планы развития (Roadmap)

• Подключение новых парсеров под другие популярные CS2-маркетплейсы (Lis-Skins, Market CSGO, Skinport, Buff163 и др.) с единым интерфейсом запуска.
• Сравнение цен напрямую между несколькими сторонними площадками в реальном времени (P2P-арбитраж).

Шаг 1. Установка Python и скачивание проекта

1. Установите Python 3.11+ с официального сайта (при установке обязательно поставьте галочку Add Python to PATH).
2. Откройте командную строку (Win + R -> cmd -> Enter) и выполните:
bash
git clone https://github.com/ezlovv/cs2-price-scanner.git
cd cs2-price-scanner

Шаг 2. Установка зависимостей

Установите необходимые библиотеки и движок браузера:
bash
pip install -r requirements.txt
python -m playwright install chromium

Шаг 3. Настройка Telegram-бота (по желанию)

1. В Telegram откройте @BotFather, отправьте /newbot, придумайте имя и скопируйте токен бота.
2. Напишите своему новому боту /start.
3. Узнайте свой цифровой ID через @userinfobot.
4. Впишите TG_BOT_TOKEN и TG_CHAT_ID в самом верху файла MoonMarket.py (если оставить значения по умолчанию, уведомления будут выводиться только в консоль).

Шаг 4. Запуск

Запустите скрипт из папки проекта и следуйте подсказкам в консоли:
bash
python MoonMarket.py

🇬🇧 Step-by-Step Beginner Guide

An asynchronous Python scanner and 24/7 monitor designed to spot CS2 item price gaps between third-party marketplaces and the Steam Community Market.

Features

• Interactive CLI Setup (MoonMarket.py): choose language & currency (Russia / RUB or USA / USDT), operation mode (single scan or 24/7 background loop every 5 minutes), and custom minimum profit multiplier right on startup.
• Automatic Browser Detection: automatically locates installed browsers (Chrome, Edge, Yandex) to pass anti-bot checks and fetch live listings with zero clutter files left on disk.
• Live Steam Verification & Telegram Alerts: validates real-time lowest_price listings via Steam API and prints clean cards to the console and Telegram.

Roadmap

• Add modular parsers for additional CS2 marketplaces (Lis-Skins, Market CSGO, Skinport, Buff163, etc.) under a unified CLI launcher.
• Real-time cross-market price comparison between third-party platforms.

Step 1. Install Python & Clone the Repo

1. Install Python 3.11+ (make sure Add Python to PATH is checked during installation).
2. Open your terminal and run:
bash
git clone https://github.com/ezlovv/cs2-price-scanner.git
cd cs2-price-scanner

Step 2. Install Dependencies

bash
pip install -r requirements.txt
python -m playwright install chromium

Step 3. Configure Telegram Alerts (Optional)

1. Create a bot via @BotFather on Telegram and copy the Bot Token.
2. Send /start to your newly created bot.
3. Get your numeric chat_id via @userinfobot.
4. Paste TG_BOT_TOKEN and TG_CHAT_ID at the top of MoonMarket.py (or leave default for console-only output).

Step 4. Run

bash
python MoonMarket.py
