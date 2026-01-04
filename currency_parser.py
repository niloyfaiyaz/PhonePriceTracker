"""
Currency Parser
"""

import re
from regions import REGIONS


def parse_price(raw_text, country_code):
    """
    Parse a raw price string into numeric amount and currency.

    Args:
        raw_text (str): Raw price string from site
        country_code (str): Country code for currency

    Returns:
        tuple: (currency, amount)
    """
    currency = REGIONS[country_code]["currency"]

    cleaned = raw_text.strip()  # Remove surrounding spaces
    cleaned = re.sub(r"[^\d,.' ]", "", cleaned)  # Keep digits and separators
    cleaned = cleaned.replace("’", "").replace(" ", "")
    cleaned = cleaned.rstrip(".")  # Remove trailing dots

    # Handle thousands separators
    if re.match(r"^\d{1,3}(\.\d{3})+$", cleaned):
        cleaned = cleaned.replace(".", "")
    elif re.match(r"^\d{1,3}(,\d{3})+$", cleaned):
        cleaned = cleaned.replace(",", "")
    elif re.match(r"^\d{1,2}(,\d{2,3})+(,\d{3})?$", cleaned):
        cleaned = cleaned.replace(",", "")
    elif "," in cleaned and "." not in cleaned:
        cleaned = cleaned.replace(",", ".")
    elif re.match(r"^\d{1,3}\.\d{3}$", cleaned):
        cleaned = cleaned.replace(".", "")

    try:
        amount = float(cleaned)
    except ValueError:
        raise ValueError(f"Could not parse amount from {raw_text}")

    return currency, amount
