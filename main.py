"""
Phone price tracker
Tracks Pixel 10 Pro prices across multiple regions, converts to SGD and reports results.
"""

# -----------------------------
# Import external libraries
# -----------------------------
from selenium_scraper import scrape_price
from regions import REGIONS
from currency_parser import parse_price
from exchange_rate import get_rate_to_sgd

def compare_all_regions():
    """
    Extract prices from all defined regions, parse currency, convert to SGD
    and track fallback exchange rates.

    Returns:
        results (dict): country_code → (price_sgd, currency, rate, fallback_used)
        no_stock (dict): country_code → "No stock" or "Parse/Rate error"
        rates_used (dict): currency → (rate, fallback_used)
    """
    results = {}
    no_stock = {}
    rates_used = {}

    for country_code, info in REGIONS.items():  # Scrape through each country
        print(f"Scraping {country_code}...")
        raw_text = scrape_price(country_code)

        if raw_text is None:  # Handle out-of-stock scenario
            no_stock[country_code] = "No stock"
            continue

        try:  # Parse currency and price
            currency, amount = parse_price(raw_text, country_code)

            # Cache exchange rates per currency
            if currency in rates_used:
                rate, used_fallback = rates_used[currency]
            else:
                rate, used_fallback = get_rate_to_sgd(currency)  # Fetch rate
                rates_used[currency] = (rate, used_fallback)

            price_sgd = round(amount * rate, 2)
            results[country_code] = (price_sgd, currency, rate, used_fallback)
        except Exception as e:
            print(f"Error parsing {country_code}: {e}")
            no_stock[country_code] = "Parse/Rate error"

    return results, no_stock, rates_used

# -----------------------------
# Reporting the extracted results
# -----------------------------
if __name__ == "__main__":
    prices, no_stock, rates_used = compare_all_regions()
    sorted_prices = sorted(prices.items(), key=lambda x: x[1][0])
    top3 = sorted_prices[:3]

    print("\n=== Pixel 10 Pro Price Report (SGD) ===")

    # Medal table for top 3 countries
    print("\n🏅 Top 3 Countries:")
    medals = ["🥇 Gold", "🥈 Silver", "🥉 Bronze"]
    for medal, (country, (price, currency, rate, fb)) in zip(medals, top3):
        note = " [fallback]" if fb else ""
        print(f"{medal}: {country:<3} | SGD {price:<8} | {currency}→SGD {rate:.4f}{note}")

    # Full list of prices
    print("\n📋 Full Price List:")
    print(f"{'Country':<8} {'Price (SGD)':<12} {'Currency':<8} {'Rate':<10} {'Note'}")
    print("-" * 55)
    for country, (price, currency, rate, fb) in sorted_prices:
        note = "fallback" if fb else ""
        print(f"{country:<8} {price:<12.2f} {currency:<8} {rate:<10.4f} {note}")

    # Countries with no stock
    if no_stock:
        print("\n❌ Countries with No Stock:")
        for country in no_stock:
            print(country)

    # Exchange rates summary
    print("\n💱 Exchange Rates Used (vs SGD):")
    for currency, (rate, fb) in rates_used.items():
        note = " (fallback)" if fb else ""
        print(f"{currency:<5} → SGD {rate:.4f}{note}")

    # Disclaimer
    print("\n⚠️ Disclaimer: Taxes and duties are not included for some countries.")
