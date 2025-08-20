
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

    # get uploads playlist id
    ch = yt.channels().list(part="contentDetails", id=args.channel_id).execute()
    upl = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]

    # page through playlist items
    vids = []
    nextPageToken = None
    while True:
        pl = yt.playlistItems().list(part="snippet,contentDetails", playlistId=upl, maxResults=50, pageToken=nextPageToken).execute()
        for it in pl.get("items", []):
            vids.append(it["contentDetails"]["videoId"])
        nextPageToken = pl.get("nextPageToken")
        if not nextPageToken or (args.max_videos and len(vids) >= args.max_videos):
            break

    vids = vids[:args.max_videos] if args.max_videos else vids

    rows = []
    for i in range(0, len(vids), 50):
        chunk = vids[i:i+50]
        vi = yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(chunk)).execute()
        for it in vi.get("items", []):
            sn = it["snippet"]; st = it["statistics"]
            rows.append({
                "video_id": it["id"],
                "title": sn.get("title"),
                "published_at": sn.get("publishedAt"),
                "view_count": int(st.get("viewCount", 0)),
                "like_count": int(st.get("likeCount", 0)) if "likeCount" in st else None,
                "comment_count": int(st.get("commentCount", 0)) if "commentCount" in st else None,
            })
    df = pd.DataFrame(rows)
    df.to_csv(args.out, index=False)
    print(f"Wrote {args.out} with {len(df)} rows")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--channel_id", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--api_key", default="")
    p.add_argument("--max_videos", type=int, default=200)
    main(p.parse_args())
