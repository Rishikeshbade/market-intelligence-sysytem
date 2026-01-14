def deduplicate(records):
    seen = set()
    unique = []

    for r in records:
        tweet_id = r.get("tweet_id")
        if tweet_id and tweet_id not in seen:
            seen.add(tweet_id)
            unique.append(r)

    return unique
