# YouTube-Analytics


# YouTube Content Performance Analytics

Fetch channel and video metrics via the YouTube Data API v3, export to CSV, and (optionally) load to BigQuery.

## Setup
1. Create an API key: https://developers.google.com/youtube/v3/getting-started
2. Put it in `.env` as `YOUTUBE_API_KEY=YOUR_KEY`
3. Install deps: `pip install -r requirements.txt`

## Run
```bash
# Fetch channel stats
python src/fetch_channel_stats.py --channel_id UC_x5XG1OV2P6uZZ5FSM9Ttw --out ./data/channel_stats.csv

# Fetch latest videos stats (by uploads playlist)
python src/fetch_videos_stats.py --channel_id UC_x5XG1OV2P6uZZ5FSM9Ttw --out ./data/video_stats.csv

# (Optional) Load CSV to BigQuery
python src/to_bigquery.py --table your_project.your_dataset.youtube_video_stats --csv ./data/video_stats.csv
```
