import asyncio
import json
import urllib.parse
import httpx

# Настройка валюты: "RUB" (рубли) или "USD" (доллары США)
CURRENCY = "RUB"

# Курс конвертации на случай, если маркетплейс отдаёт цены в USD, а выбран режим RUB
USD_TO_RUB = 85.0

CURRENCY_CONFIG = {
    "RUB": {"api_code": "RUB", "steam_id": 5, "symbol": "RUB"},
    "USD": {"api_code": "USD", "steam_id": 1, "symbol": "USD"},
}


async def get_base_prices(client: httpx.AsyncClient, currency: str) -> dict[str, float]:
    cfg = CURRENCY_CONFIG[currency]
    print(f"1/3 Loading CS2 market base prices ({cfg['symbol']})...")
    parts = ["https://", "market.", "csgo.", "com", f"/api/v2/prices/{cfg['api_code']}.json"]
    resp = await client.get("".join(parts), headers={"User-Agent": "Mozilla/5.0"}, timeout=25.0)
    resp.raise_for_status()
    prices = {}
    for item in resp.json().get("items", []):
        name = item.get("market_hash_name", "").lower().strip()
        val = item.get("price")
        if name and val:
            prices[name] = float(val)
    print(f"   Loaded items from price database: {len(prices)}")
    return prices


async def check_real_steam_price(
    client: httpx.AsyncClient, market_hash_name: str, steam_currency_id: int
) -> float | None:
    encoded = urllib.parse.quote(market_hash_name)
    parts = [
        "https://",
        "steamcommunity.",
        "com",
        f"/market/priceoverview/?appid=730&currency={steam_currency_id}&market_hash_name={encoded}",
    ]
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
    currency = CURRENCY.upper()
    if currency not in CURRENCY_CONFIG:
        raise ValueError("CURRENCY must be 'RUB' or 'USD'")
    cfg = CURRENCY_CONFIG[currency]

    with open("moon_items.json", "r", encoding="utf-8") as f:
        moon_items = json.load(f)
    print(f"Loaded listings from moon_items.json: {len(moon_items)}")

    async with httpx.AsyncClient(follow_redirects=True) as client:
        base_prices = await get_base_prices(client, currency)

        seen = set()
        candidates = []
        for item in moon_items:
            raw_name = item.get("name", "").strip()
            norm_name = raw_name.lower()
            if not norm_name or norm_name in seen:
                continue
            seen.add(norm_name)

            raw_moon = float(item.get("price") or 0)
            if currency == "RUB":
                market_price = round(raw_moon * USD_TO_RUB, 2) if raw_moon < 10 else raw_moon
            else:
                market_price = round(raw_moon, 2)

            ref_price = base_prices.get(norm_name)
            if not ref_price or ref_price <= 0 or market_price <= 0:
                continue

            mult = market_price / ref_price
            profit = market_price - ref_price
            candidates.append((mult, profit, raw_name, ref_price, market_price))

        candidates.sort(key=lambda x: x[0], reverse=True)
        print(f"2/3 Unique items checked: {len(seen)}. Top 25 opportunities:\n")

        with open("deals.txt", "w", encoding="utf-8") as out:
            for mult, profit, name, ref_p, mn_p in candidates[:25]:
                real_steam = await check_real_steam_price(client, name, cfg["steam_id"])
                steam_str = (
                    f"{real_steam} {cfg['symbol']}"
                    if real_steam
                    else f"~{ref_p} {cfg['symbol']} (base)"
                )
                real_mult = (mn_p / real_steam) if real_steam else mult

                line = f"[x{real_mult:.2f}] {name} | Steam: {steam_str} -> Market: {mn_p} {cfg['symbol']}"
                print(line)
                out.write(line + "\n")
                await asyncio.sleep(1.5)

        print("\n3/3 Done! Report saved to deals.txt")


if __name__ == "__main__":
    asyncio.run(main())
