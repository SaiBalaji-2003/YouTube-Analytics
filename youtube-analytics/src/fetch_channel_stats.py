
import argparse, os
from googleapiclient.discovery import build
import pandas as pd
from dotenv import load_dotenv

def main(args):
    load_dotenv()
    api_key = os.getenv("YOUTUBE_API_KEY") or args.api_key
    if not api_key:
        raise ValueError("Provide API key via --api_key or .env YOUTUBE_API_KEY")
    yt = build("youtube", "v3", developerKey=api_key)

    resp = yt.channels().list(part="snippet,contentDetails,statistics", id=args.channel_id).execute()
    items = resp.get("items", [])
    if not items:
        raise ValueError("Channel not found")

    stats = items[0]["statistics"]
    snippet = items[0]["snippet"]
    out = {
        "channel_id": args.channel_id,
        "title": snippet.get("title"),
        "country": snippet.get("country"),
        "published_at": snippet.get("publishedAt"),
        "view_count": int(stats.get("viewCount", 0)),
        "subscriber_count": int(stats.get("subscriberCount", 0)),
        "video_count": int(stats.get("videoCount", 0))
    }
    df = pd.DataFrame([out])
    df.to_csv(args.out, index=False)
    print(f"Wrote {args.out}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--channel_id", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--api_key", default="")
    main(p.parse_args())
