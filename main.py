from scraper.twitter_scraper import scrape_tweets
from processing.cleaner import clean_text
from processing.deduplicator import deduplicate
import pandas as pd

def main():
    print("Starting Twitter/X scraping...")

    tweets = scrape_tweets(max_tweets=50)

    if not tweets:
        print("No tweets collected.")
        return

    # Deduplicate
    tweets = deduplicate(tweets)

    # Create DataFrame
    df = pd.DataFrame(tweets)

    # Clean text
    df["clean_content"] = df["content"].apply(clean_text)

    # Save output
    df.to_csv("tweets.csv", index=False)

    print(f"Scraping completed. Total tweets saved: {len(df)}")
    print(df.head())

if __name__ == "__main__":
    main()
