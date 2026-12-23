# 🎯 CS2 Price Anomaly Scanner & 24/7 Monitor

🇷🇺 **Русский** | 🇬🇧 **English**

«Делай много из ничего / Building big things from scratch»

---

## 🇷🇺 Подробная инструкция для новичков (с нуля)

Асинхронный парсер и 24/7-монитор ценовых расхождений на скины CS2 между сторонними маркетплейсами и торговой площадкой Steam.

### ✨ Возможности
* **Интерактивный запуск (`MoonMarket.py`)** — выбор языка и валюты (**Россия / RUB** или **USA / USDT**), режима работы (разовый скан или бесконечный мониторинг каждые 5 минут) и минимального множителя выгоды (`x1.5`, `x2.0` и т.д.) прямо при старте.
* **Автоопределение браузера и обход защиты** — автоматически находит установленный браузер на ПК (Chrome, Edge, Яндекс Браузер) и собирает данные в фоновом режиме без лишних файлов на диске.
* **Верификация через Steam API и Telegram** — проверяет реальную минимальную цену (`lowest_price`) в Steam и присылает готовые карточки находок в консоль и Telegram.

### 🗺️ Планы развития (Roadmap)
* Подключение новых парсеров под другие популярные CS2-маркетплейсы (**Lis-Skins**, **Market CSGO**, **Skinport**, **Buff163**) с единым меню запуска.
* Прямой P2P-арбитраж между несколькими сторонними площадками в реальном времени.

---

### 🚀 Шаг 1. Установка Python и скачивание проекта

1. Установите **Python 3.11+** с официального сайта (при установке обязательно поставьте галочку **Add Python to PATH**).
2. Скачайте проект одним из двух способов:
   * **Без Git (самый простой):** нажмите сверху зелёную кнопку **`<> Code`** → **`Download ZIP`**, распакуйте архив в любую папку, кликните в **адресную строку Проводника** внутри этой папки, напишите **`cmd`** и нажмите **Enter** (откроется консоль сразу в нужной папке).
   * **Через Git:** откройте командную строку и выполните:

```bash
git clone https://github.com/ezlovv/cs2-price-scanner.git
cd cs2-price-scanner
```

### 📦 Шаг 2. Установка зависимостей

В открытом окне командной строки установите необходимые библиотеки и движок браузера:

```bash
py -m pip install -r requirements.txt
py -m playwright install chromium
```
*(На Linux/macOS вместо `py` используйте `python3`).*

### 🤖 Шаг 3. Настройка Telegram-бота (по желанию)

1. В Telegram откройте `@BotFather`, отправьте `/newbot`, придумайте имя и скопируйте **токен бота**.
2. Перейдите в своего нового бота и нажмите кнопку **Запустить (`/start`)**.
3. Узнайте свой цифровой ID через бота `@userinfobot`.
4. Откройте файл `MoonMarket.py` и впишите свои данные в самом верху (`TG_BOT_TOKEN` и `TG_CHAT_ID`). Если оставить значения по умолчанию, уведомления будут выводиться только в консоль.

### ▶️ Шаг 4. Запуск и прохождение капчи (один раз)

1. Запустите скрипт из папки проекта:

```bash
py MoonMarket.py
```

2. **При самом первом запуске** откроется окно браузера: если появится проверка от защиты сайта или капча — **пройдите её один раз вручную** (на это даётся 12 секунд). Скрипт запомнит сессию в локальную папку `browser_profile`, и все последующие запуски и циклы будут проходить автоматически без повторной капчи.

---

## 🇬🇧 Step-by-Step Beginner Guide

An asynchronous Python scanner and 24/7 monitor designed to spot CS2 item price gaps between third-party marketplaces and the Steam Community Market.

### ✨ Features
* **Interactive CLI Setup (`MoonMarket.py`)** — choose language & currency (**Russia / RUB** or **USA / USDT**), operation mode (single scan or 24/7 background loop every 5 minutes), and custom minimum profit multiplier right on startup.
* **Automatic Browser Detection** — automatically locates installed browsers (Chrome, Edge, Yandex) to pass anti-bot checks and fetch live listings with zero clutter files left on disk.
* **Live Steam Verification & Telegram Alerts** — validates real-time `lowest_price` listings via Steam API and sends clean cards to the console and Telegram.

### 🗺️ Roadmap
* Add modular parsers for additional CS2 marketplaces (**Lis-Skins**, **Market CSGO**, **Skinport**, **Buff163**) under a unified CLI launcher.
* Real-time cross-market price comparison between third-party platforms.

---

### 🚀 Step 1. Install Python & Download the Project

1. Install **Python 3.11+** (make sure **Add Python to PATH** is checked during installation).
2. Download the repository using either method:
   * **Without Git (easiest):** click the green **`<> Code`** button → **`Download ZIP`**, extract the archive, click the **File Explorer address bar** inside the extracted folder, type **`cmd`**, and press **Enter** to open the terminal directly in the project directory.
   * **Via Git:** open your terminal and run:

```bash
git clone https://github.com/ezlovv/cs2-price-scanner.git
cd cs2-price-scanner
```

### 📦 Step 2. Install Dependencies

```bash
py -m pip install -r requirements.txt
py -m playwright install chromium
```
*(Use `python3` instead of `py` on Linux/macOS).*

### 🤖 Step 3. Configure Telegram Alerts (Optional)

1. Create a bot via `@BotFather` on Telegram and copy the **Bot Token**.
2. Send `/start` to your newly created bot.
3. Get your numeric `chat_id` via `@userinfobot`.
4. Paste `TG_BOT_TOKEN` and `TG_CHAT_ID` at the top of `MoonMarket.py` (or leave default for console-only output).

### ▶️ Step 4. Run & Solve Captcha (One-Time Setup)

1. Start the script from the project folder:

```bash
py MoonMarket.py
```

2. **On the very first run**, a browser window will open: if an anti-bot check or captcha appears, **complete it once manually** (you have 12 seconds). The session is saved locally into `browser_profile`, so all subsequent runs and monitoring loops will work automatically without requiring the captcha again.
