from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import random

def scrape_tweets(max_tweets=50):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())

    # ✅ CORRECT Selenium 4 initialization
    driver = webdriver.Chrome(
        service=service,
        options=options
    )

    tweets = []

    try:
        driver.get("https://x.com/search?q=%23nifty50&src=typed_query")

        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.TAG_NAME, "article"))
        )

        time.sleep(random.uniform(2, 4))

        articles = driver.find_elements(By.TAG_NAME, "article")

        for article in articles[:max_tweets]:
            tweets.append({
                "content": article.text.replace("\n", " "),
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            })

    except Exception as e:
        print("Scraping failed:", e)

    finally:
        driver.quit()

    return tweets
