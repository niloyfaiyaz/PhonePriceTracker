"""
Extraction of prices using selenium
"""

# -----------------------------
# Import Selenium Libraries
# -----------------------------
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# -----------------------------
# Import Selenium External File
# -----------------------------
from selenium_driver import create_driver
from regions import REGIONS

def scrape_price(region):
    """
    Scraping price function for a given region.

    Args:
        region (str): Country code, e.g. 'US', 'SG'

    Returns:
        str or None: Raw price text if found, else None
    """
    driver = create_driver()
    driver.get(REGIONS[region]["url"])  # Go to region URL
    time.sleep(2)  # Ensure page is loaded

    try:
        # Try selecting default variant (may fail if not available)
        try:
            driver.find_element(By.CSS_SELECTOR, 'button[data-test-variation="13"]').click()  # Phone Size
            driver.find_element(By.CSS_SELECTOR, 'button[data-test-variation="3"]').click()   # Phone Color
            driver.find_element(By.CSS_SELECTOR, 'button[data-test-variation="256"]').click() # Storage
        except Exception:
            pass  # Some regions preselect or lack these options

        # Wait for price element to appear
        price_el = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'div.e6mGgc[data-test-price]'))
        )
        raw_text = price_el.text
        driver.quit()
        return raw_text

    except Exception:
        print(f"No stock detected for {region}")
        driver.quit()
        return None
