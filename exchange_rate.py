"""
exchange_rate.py
Gets exchange rate to SGD using Frankfurter API (no key required).
Robust version: HTTP, retries and fallback rates with indication.
"""

import requests, time

FALLBACK_RATES = {
    "SGD": 1.0,
    "TWD": 0.041,
    "DKK": 0.20,
    "CZK": 0.062,
}


def get_rate_to_sgd(currency_code, retries=3, delay=2):
    """
    Fetch exchange rate for given currency to SGD.

    Args:
        currency_code (str): e.g. 'USD'
        retries (int): Number of retry attempts
        delay (int): Delay between retries

    Returns:
        tuple: (rate, used_fallback: bool)
    """
    if currency_code in FALLBACK_RATES:
        return FALLBACK_RATES[currency_code], True

    url = f"http://api.frankfurter.app/latest?from={currency_code}&to=SGD"

    for attempt in range(retries):
        try:
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            rates = data.get("rates")
            if rates and "SGD" in rates:
                rate = rates["SGD"]
                if 0.00001 < rate < 20:
                    return rate, False
        except Exception as e:
            print(f"Attempt {attempt + 1} failed for {currency_code}: {e}")
            time.sleep(delay)

    if currency_code in FALLBACK_RATES:
        print(f"Using fallback rate for {currency_code}")
        return FALLBACK_RATES[currency_code], True

    raise RuntimeError(f"Failed to fetch rate for {currency_code} after {retries} retries")
