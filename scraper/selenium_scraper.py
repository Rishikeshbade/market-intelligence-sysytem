from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import random
import pandas as pd

def selenium_scrape_fallback(max_tweets=20):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    tweet_data = []

    try:
        driver.get("https://x.com/search?q=%23nifty50&src=typed_query")

        wait = WebDriverWait(driver, 20)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "article")))

        # Scroll to load more tweets
        last_height = driver.execute_script("return document.body.scrollHeight")

        while len(tweet_data) < max_tweets:
            articles = driver.find_elements(By.TAG_NAME, "article")

            for article in articles:
                if len(tweet_data) >= max_tweets:
                    break

                try:
                    content = article.text.replace("\n", " ")

                    tweet_data.append({
                        "hashtag": "#nifty50",
                        "content": content,
                        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                        "username": "unknown",
                        "likes": 0,
                        "retweets": 0,
                        "replies": 0
                    })
                except Exception:
                    continue

            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(random.uniform(2, 4))

            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

    except Exception as e:
        print("Selenium fallback failed:", e)

    finally:
        driver.quit()

    return tweet_data


# Standalone test
if __name__ == "__main__":
    tweets = selenium_scrape_fallback(10)
    df = pd.DataFrame(tweets)
    print(df.head())
