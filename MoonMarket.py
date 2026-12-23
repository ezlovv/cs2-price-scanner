import asyncio
import os
import urllib.parse
import httpx
from playwright.async_api import async_playwright

USD_TO_RUB = 85.0
PRICE_FROM = 15
PRICE_TO = 80
PAGES_TO_SCAN = 60
CHECK_INTERVAL_SEC = 300  # 5 минут между циклами в режиме 24/7

TG_BOT_TOKEN = "ВСТАВЬ_ТОКЕН_БОТА"
TG_CHAT_ID = "ВСТАВЬ_СВОЙ_CHAT_ID"

LOCALES = {
    "RU": {
        "api_code": "RUB",
        "steam_id": 5,
        "symbol": "руб.",
        "started_once": "\n=== РАЗОВЫЙ СКАН ЦЕН CS2 | Регион: Россия (RUB) | Мин. множитель: x{mult} ===",
        "started_loop": "\n=== МОНИТОРИНГ 24/7 (каждые 5 мин) | Регион: Россия (RUB) | Мин. множитель: x{mult} ===",
        "cycle_start": "\n[Сканирование] Начинаю проверку маркетплейса...",
        "browser_wait": "[Сканирование] Собираю свежие лоты в фоновом режиме (~60 сек)...",
        "collected": "[Сканирование] Собрано лотов: {count}. Сверяю со Steam...",
        "none_found": "[Результат] Подскоков выше x{mult} в этом цикле не найдено.",
        "saved_txt": "[Готово] Найдено связок: {count}. Полный отчёт сохранён в deals.txt",
        "cycle_end": "[Ожидание] Цикл завершён. Следующая проверка через {sec} сек.\n------------------------------------------------------------",
        "cycle_err": "[Ошибка] {err}",
        "base_tag": "(база)",
        "card_console": (
            "\n  >>> НАЙДЕН ПОДСКОК [x{mult:.2f}] <<<\n"
            "  Предмет : {name}\n"
            "  Steam   : {steam}\n"
            "  Маркет  : {market} {sym}\n"
            "  Ссылка  : {url}"
        ),
        "card_tg": (
            "🚀 <b>Новый подскок (x{mult:.2f})</b>\n"
            "Предмет: <code>{name}</code>\n"
            "Steam: <b>{steam}</b> → Маркет: <b>{market} {sym}</b>\n"
            "<a href='{url}'>Открыть лот в Steam</a>"
        ),
    },
    "EN": {
        "api_code": "USD",
        "steam_id": 1,
        "symbol": "USDT",
        "started_once": "\n=== SINGLE CS2 PRICE SCAN | Region: USA (USDT) | Min multiplier: x{mult} ===",
        "started_loop": "\n=== 24/7 MONITOR (every 5 min) | Region: USA (USDT) | Min multiplier: x{mult} ===",
        "cycle_start": "\n[Scan] Starting market check...",
        "browser_wait": "[Scan] Fetching fresh listings in background (~60 sec)...",
        "collected": "[Scan] Collected listings: {count}. Verifying with Steam...",
        "none_found": "[Result] No price spikes above x{mult} found in this cycle.",
        "saved_txt": "[Done] Opportunities found: {count}. Full report saved to deals.txt",
        "cycle_end": "[Idle] Cycle finished. Next scan in {sec} sec.\n------------------------------------------------------------",
        "cycle_err": "[Error] {err}",
        "base_tag": "(base)",
        "card_console": (
            "\n  >>> PRICE SPIKE DETECTED [x{mult:.2f}] <<<\n"
            "  Item   : {name}\n"
            "  Steam  : {steam}\n"
            "  Market : {market} {sym}\n"
            "  Link   : {url}"
        ),
        "card_tg": (
            "🚀 <b>New Price Spike (x{mult:.2f})</b>\n"
            "Item: <code>{name}</code>\n"
            "Steam: <b>{steam}</b> → Market: <b>{market} {sym}</b>\n"
            "<a href='{url}'>Open listing on Steam</a>"
        ),
    },
}

def setup_session() -> tuple[dict, bool, float]:
    print("============================================================")
    print("  1. Язык и валюта / Language & Currency:")
    print("     [1] Россия — Русский (RUB)")
    print("     [2] USA    — English (USDT)")
    lang_choice = input("  Выбор / Choice (по умолчанию 1): ").strip()
    loc = LOCALES["EN"] if lang_choice == "2" else LOCALES["RU"]

    print("\n  2. Режим работы / Operation Mode:")
    print("     [1] Разовый скан (вывод в консоль) / Single scan (console output)")
    print("     [2] Мониторинг 24/7 (каждые 5 мин) / 24/7 Monitor (every 5 min)")
    mode_choice = input("  Выбор / Choice (по умолчанию 2): ").strip()
    is_loop = mode_choice != "1"

    raw_mult = input("\n  3. Минимальный множитель / Min multiplier (например 1.5 или 2.0, Enter = 1.5): ").strip().replace(",", ".")
    try:
        min_mult = float(raw_mult) if raw_mult else 1.5
    except ValueError:
        min_mult = 1.5

    return loc, is_loop, min_mult

async def send_telegram(client: httpx.AsyncClient, text: str) -> None:
    if not TG_BOT_TOKEN or "ВСТАВЬ" in TG_BOT_TOKEN:
        print("[TG] Токен не вписан!")
        return
    parts = ["https://", "api.", "telegram.", "org", f"/bot{TG_BOT_TOKEN}/sendMessage"]
    try:
        resp = await client.post(
            "".join(parts),
            json={
                "chat_id": str(TG_CHAT_ID).strip(),
                "text": text,
                "parse_mode": "HTML",
                "disable_web_page_preview": True,
            },
            timeout=15.0,
        )
        if resp.status_code != 200:
            print(f"[TG Ошибка {resp.status_code}]: {resp.text}")
        else:
            print("[TG] Успешно отправлено в Telegram!")
    except Exception as e:
        print(f"[TG Сбой соединения]: {e}")


async def fetch_market_via_browser(loc: dict) -> list[dict]:
    async with async_playwright() as p:
        possible_browsers = [
            os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
            os.path.expandvars(r"%PROGRAMFILES(X86)%\Google\Chrome\Application\chrome.exe"),
            os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
            os.path.expandvars(r"%PROGRAMFILES(X86)%\Microsoft\Edge\Application\msedge.exe"),
            os.path.expandvars(r"%PROGRAMFILES%\Microsoft\Edge\Application\msedge.exe"),
            os.path.expandvars(r"%PROGRAMFILES(X86)%\Yandex\YandexBrowser\Application\browser.exe"),
            os.path.expandvars(r"%PROGRAMFILES%\Yandex\YandexBrowser\Application\browser.exe"),
            os.path.expandvars(r"%LOCALAPPDATA%\Yandex\YandexBrowser\Application\browser.exe"),
        ]
        browser_exe = next((path for path in possible_browsers if os.path.exists(path)), None)
        launch_kwargs = {
            "user_data_dir": "./browser_profile",
            "headless": False,
            "args": ["--disable-blink-features=AutomationControlled"],
        }
        if browser_exe:
            launch_kwargs["executable_path"] = browser_exe
        context = await p.chromium.launch_persistent_context(**launch_kwargs)
        await context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        page = context.pages[0] if context.pages else await context.new_page()
        print(loc["browser_wait"])
        await page.goto("".join(["https://", "moon.", "market", "/ru/shop/cs2"]), wait_until="domcontentloaded", timeout=60000)
        await page.wait_for_timeout(12000)
        js_code = f"""async () => {{ let all = []; for (let p = 1; p <= {PAGES_TO_SCAN}; p++) {{ const r = await fetch(`/?page_load=ajax&url=/ajax/market2.ajax&currency=rub&app_id=730&filters=&mm_search=&sort=price_desc&float_from=&float_to=&price_from={PRICE_FROM}&price_to={PRICE_TO}&page_id=${{p}}&seller=`, {{ headers: {{ "X-Requested-With": "XMLHttpRequest" }} }}); const text = await r.text(); if (text.trim().startsWith("<")) throw new Error("HTTP " + r.status); const j = JSON.parse(text); if (!j.items || j.items.length === 0) break; all.push(...j.items); await new Promise(res => setTimeout(res, 1500)); }} return all; }}"""
        items_collected = await page.evaluate(js_code)
        await context.close()
    return items_collected

async def get_base_prices(client: httpx.AsyncClient, api_code: str) -> dict[str, float]:
    parts = ["https://", "market.", "csgo.", "com", f"/api/v2/prices/{api_code}.json"]
    resp = await client.get("".join(parts), headers={"User-Agent": "Mozilla/5.0"}, timeout=25.0)
    resp.raise_for_status()
    return {item.get("market_hash_name", "").lower().strip(): float(item["price"]) for item in resp.json().get("items", []) if item.get("market_hash_name") and item.get("price")}

async def check_real_steam_price(client: httpx.AsyncClient, market_hash_name: str, steam_currency_id: int) -> float | None:
    encoded = urllib.parse.quote(market_hash_name)
    parts = ["https://", "steamcommunity.", "com", f"/market/priceoverview/?appid=730&currency={steam_currency_id}&market_hash_name={encoded}"]
    try:
        resp = await client.get("".join(parts), headers={"User-Agent": "Mozilla/5.0"}, timeout=15.0)
        data = resp.json() if resp.status_code == 200 else {}
        raw = data.get("lowest_price") or data.get("median_price") if data.get("success") else None
        cleaned = "".join(c for c in raw if c.isdigit() or c in ",.").replace(",", ".") if raw else ""
        return float(cleaned) if cleaned else None
    except Exception:
        return None

async def run_cycle(loc: dict, min_mult: float) -> None:
    market_items = await fetch_market_via_browser(loc)
    print(loc["collected"].format(count=len(market_items)))
    if not market_items:
        return
    async with httpx.AsyncClient(follow_redirects=True) as client:
        base_prices = await get_base_prices(client, loc["api_code"])
        checked, candidates = set(), []
        for item in market_items:
            raw_name = item.get("name", "").strip()
            norm_name = raw_name.lower()
            if not norm_name or norm_name in checked:
                continue
            checked.add(norm_name)
            raw_val = float(item.get("price") or 0)
            market_price = (round(raw_val * USD_TO_RUB, 2) if raw_val < 10 else raw_val) if loc["api_code"] == "RUB" else round(raw_val, 2)
            ref_price = base_prices.get(norm_name)
            if ref_price and ref_price > 0 and market_price > 0 and (market_price / ref_price) >= min_mult:
                candidates.append((market_price / ref_price, raw_name, ref_price, market_price))
        candidates.sort(key=lambda x: x[0], reverse=True)
        found = 0
        for mult, name, ref_p, mn_p in candidates[:25]:
            real_steam = await check_real_steam_price(client, name, loc["steam_id"])
            real_mult = (mn_p / real_steam) if real_steam else mult
            if real_steam and real_mult < min_mult:
                continue
            found += 1
            steam_str = f"{real_steam} {loc['symbol']}" if real_steam else f"~{ref_p} {loc['symbol']} {loc['base_tag']}"
            steam_url = "".join(["https://", "steamcommunity.", "com", f"/market/listings/730/{urllib.parse.quote(name)}"])
            print(loc["card_console"].format(mult=real_mult, name=name, steam=steam_str, market=mn_p, sym=loc["symbol"], url=steam_url))
            await send_telegram(client, loc["card_tg"].format(mult=real_mult, name=name, steam=steam_str, market=mn_p, sym=loc["symbol"], url=steam_url))
            await asyncio.sleep(1.5)
        if found == 0:
            print(loc["none_found"].format(mult=min_mult))

async def main() -> None:
    loc, is_loop, min_mult = setup_session()
    if not is_loop:
        print(loc["started_once"].format(mult=min_mult))
        await run_cycle(loc, min_mult)
        return
    print(loc["started_loop"].format(mult=min_mult))
    while True:
        try:
            print(loc["cycle_start"])
            await run_cycle(loc, min_mult)
            print(loc["cycle_end"].format(sec=CHECK_INTERVAL_SEC))
        except Exception as e:
            print(loc["cycle_err"].format(err=e))
        await asyncio.sleep(CHECK_INTERVAL_SEC)

if __name__ == "__main__":
    asyncio.run(main())
