import asyncio
import json
import urllib.parse
import httpx

# Внутренний курс конвертации USD -> RUB для нормализации цен маркета
USD_TO_RUB = 85.0

async def get_base_prices(client: httpx.AsyncClient) -> dict[str, float]:
    print("1/3 Загружаю базу рыночных цен CS2 в рублях...")
    parts = ["https://", "market.", "csgo.", "com", "/api/v2/prices/RUB.json"]
    resp = await client.get("".join(parts), headers={"User-Agent": "Mozilla/5.0"}, timeout=25.0)
    resp.raise_for_status()
    prices = {}
    for item in resp.json().get("items", []):
        name = item.get("market_hash_name", "").lower().strip()
        val = item.get("price")
        if name and val:
            prices[name] = float(val)
    print(f"   Загружено предметов из базы цен: {len(prices)}")
    return prices

async def check_real_steam_price(client: httpx.AsyncClient, market_hash_name: str) -> float | None:
    encoded = urllib.parse.quote(market_hash_name)
    parts = ["https://", "steamcommunity.", "com", f"/market/priceoverview/?appid=730&currency=5&market_hash_name={encoded}"]
    try:
        resp = await client.get("".join(parts), headers={"User-Agent": "Mozilla/5.0"}, timeout=15.0)
        if resp.status_code != 200:
            return None
        data = resp.json()
        if not data.get("success"):
            return None
        raw = data.get("lowest_price") or data.get("median_price")
        if not raw:
            return None
        cleaned = "".join(c for c in raw if c.isdigit() or c in ",.").replace(",", ".")
        return float(cleaned) if cleaned else None
    except Exception:
        return None

async def main() -> None:
    with open("moon_items.json", "r", encoding="utf-8") as f:
        moon_items = json.load(f)
    print(f"Прочитано лотов из moon_items.json: {len(moon_items)}")

    async with httpx.AsyncClient(follow_redirects=True) as client:
        base_prices = await get_base_prices(client)

        seen = set()
        candidates = []
        for item in moon_items:
            raw_name = item.get("name", "").strip()
            norm_name = raw_name.lower()
            if not norm_name or norm_name in seen:
                continue
            seen.add(norm_name)

            raw_moon = float(item.get("price") or 0)
            # Нормализация цен из USD в RUB при необходимости
            moon_price = round(raw_moon * USD_TO_RUB, 2) if raw_moon < 10 else raw_moon

            ref_price = base_prices.get(norm_name)
            if not ref_price or ref_price <= 0 or moon_price <= 0:
                continue

            mult = moon_price / ref_price
            profit = moon_price - ref_price
            candidates.append((mult, profit, raw_name, ref_price, moon_price))

        candidates.sort(key=lambda x: x[0], reverse=True)
        print(f"2/3 Уникальных скинов проверено: {len(seen)}. Показываю реальный ТОП-25:\n")

        with open("deals.txt", "w", encoding="utf-8") as out:
            for mult, profit, name, ref_p, mn_p in candidates[:25]:
                real_steam = await check_real_steam_price(client, name)
                steam_str = f"{real_steam} руб" if real_steam else f"~{ref_p} руб (база)"
                real_mult = (mn_p / real_steam) if real_steam else mult

                line = f"[x{real_mult:.2f}] {name} | Steam: {steam_str} -> Moon: {mn_p} руб"
                print(line)
                out.write(line + "\n")
                await asyncio.sleep(1.5)

        print("\n3/3 Готово! Список обновлён в deals.txt")

if __name__ == "__main__":
    asyncio.run(main())
