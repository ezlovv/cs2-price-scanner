# CS2 Market Price Arbitrage & Anomaly Scanner

🇷🇺 **Русский** | 🇬🇧 **English**

---

## 🇷🇺 Описание проекта

Асинхронный Python-парсер для поиска ценовых расхождений и недооценённых скинов CS2 между сторонними маркетплейсами и торговой площадкой Steam.

### Основные возможности
- **Асинхронный сбор данных (`httpx`, `asyncio`)**: быстрая загрузка сводной базы рыночных цен CS2 (27 000+ предметов) в рублях и обработка выгрузок маркетплейсов.
- **Поиск ценовых аномалий**: автоматическая нормализация валют (`USD -> RUB`), расчёт множителя выгоды и сортировка самых выгодных позиций.
- **Точечная верификация через Steam API**: проверка актуальной минимальной цены (`lowest_price`) на торговой площадке Steam с соблюдением задержек во избежание лимитов (rate-limit).
- **Экспорт отчётов**: автоматическое сохранение отсортированного списка найденных связок в текстовый файл `deals.txt`.

### Стек технологий
- **Python 3.11+**
- **`httpx`** — асинхронные HTTP-запросы
- **`asyncio`** — конкурентное выполнение и управление паузами

### Как установить и запустить

1. Клонируйте репозиторий и перейдите в папку проекта:
```bash
git clone https://github.com/ezlovv/cs2-price-scanner.git
cd cs2-price-scanner
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Подготовьте данные маркетплейса: поместите JSON-выгрузку лотов маркетплейса в корень проекта под именем `moon_items.json` (каждый объект должен содержать поля `name` и `price`).

4. Запустите сканер:
```bash
python parser.py
```
После завершения работы скрипт выведет топ найденных связок в консоль и сохранит полный отчёт в файл `deals.txt`.

---

## 🇬🇧 Project Overview

An asynchronous Python parser and analyzer designed to detect price discrepancies and undervalued CS2 items between third-party marketplaces and the Steam Community Market.

### Key Features
- **Asynchronous Data Fetching (`httpx`, `asyncio`)**: fast retrieval of aggregated CS2 market price databases (27,000+ items) and marketplace item dumps.
- **Price Anomaly Detection**: automatic currency normalization (`USD` to `RUB`), profit margin calculation, and ranking by price multiplier.
- **Live Steam Market Verification**: targeted validation of real-time `lowest_price` listings via the Steam Community Market API with built-in rate-limit delays.
- **Automated Reporting**: exports sorted arbitrage opportunities directly into `deals.txt`.

### Tech Stack
- **Python 3.11+**
- **`httpx`** — async HTTP client
- **`asyncio`** — asynchronous execution and rate-limit handling

### Installation & Usage

1. Clone the repository:
```bash
git clone https://github.com/ezlovv/cs2-price-scanner.git
cd cs2-price-scanner
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Prepare marketplace data: place your marketplace items JSON dump in the project root as `moon_items.json` (each item object should contain `name` and `price` fields).

4. Run the scanner:
```bash
python parser.py
```
The script will print the top price discrepancies to the console and save the full report to `deals.txt`.
