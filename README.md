# CS2 Price Anomaly Scanner

🇷🇺 **Русский** | 🇬🇧 **English**

---

## 🇷🇺 О проекте

Асинхронный инструмент на Python для поиска расхождений цен скинов CS2 между маркетплейсами и Steam (поддерживает работу как в **RUB**, так и в **USD**).

### Возможности
- **Мультивалютность (`RUB` / `USD`)**: переключение валюты базы и Steam API в одной переменной `CURRENCY` в начале скрипта.
- **Асинхронный парсинг**: быстрая загрузка сводного каталога цен CS2 (27 000+ предметов) через `httpx` и `asyncio`.
- **Верификация в Steam**: проверка актуальной минимальной цены лота с учётом пауз между запросами и сохранение отчёта в `deals.txt`.

### Запуск

1. Скачайте проект и установите зависимости:
```bash
git clone https://github.com
cd cs2-price-scanner
pip install -r requirements.txt
```

2. Выберите нужную валюту в файле `parser.py` (`CURRENCY = "RUB"` или `CURRENCY = "USD"`), положите файл выгрузки `moon_items.json` в папку проекта и запустите:
```bash
python parser.py
```

---

## 🇬🇧 Overview

An asynchronous Python tool for spotting CS2 item price gaps between third-party marketplaces and Steam, with built-in support for both **USD** and **RUB**.

### Features
- **Multi-Currency Mode (`USD` / `RUB`)**: switch between US Dollars and Russian Rubles via a single `CURRENCY` setting at the top of `parser.py`.
- **Async Price Aggregation**: fetches 27,000+ CS2 market reference prices using `httpx` and `asyncio`.
- **Live Steam Verification**: checks real-time `lowest_price` listings via Steam's endpoint with rate-limit delays and saves ranked results to `deals.txt`.

### Quick Start

1. Clone the repository and install dependencies:
```bash
git clone https://github.com
cd cs2-price-scanner
pip install -r requirements.txt
```

2. Set `CURRENCY = "USD"` (or `"RUB"`) inside `parser.py`, place your marketplace JSON dump as `moon_items.json` in the root folder, and run:
```bash
python parser.py
```
