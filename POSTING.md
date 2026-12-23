# Leoveda daily posting

This repo holds media for Leoveda's YouTube and Instagram. Files here are public until removed.

## Accounts (via Zapier MCP)
- YouTube: channel "Leoveda" (@leoveda1), id `UC3QswnK9_Eu8ad661ikKa6A`, default YouTube connection.
- Instagram: @leoveda_official, IG user id `17841445273070428`, Zapier connection `028e7f57-a15c-8aaf-8312-dce887b0bb9f`.
  NEVER post to any other Instagram account (e.g. "कादरी शिफाखाना" / qadrishifakhana_).

## Daily run (one item per day)
1. `git pull`. Open `queue.json`, take the first item whose `status` is not `done`.
2. Files: `<folder>/video.mp4`, `<folder>/thumb.jpg`, `<folder>/meta.json`.
   Public URL = `base_raw` + path.
3. YouTube (if in `platforms` and not in `done`): Zapier YouTube `upload_video` with
   title=`yt_title`, description=`yt_description`, tags=`yt_tags`, privacy `public`,
   default_language `hi`, made_for_kids false, thumbnail = thumb URL (long videos only; Shorts ignore custom thumbs).
4. Instagram (if in `platforms` and not in `done`): raw Graph API, not the Publish Video action (it times out on long videos):
   - POST `https://graph.facebook.com/v19.0/17841445273070428/media` JSON
     `{"media_type":"REELS","share_to_feed":true,"video_url":<url>,"caption":<ig_caption>}` → container id
   - GET `<container>?fields=status_code` until `FINISHED` (can take several minutes)
   - POST `https://graph.facebook.com/v19.0/17841445273070428/media_publish` JSON `{"creation_id":<container>}`
   - Before creating a container, check `/17841445273070428/media` that the reel isn't already posted.
5. Record ids in `done`, set `posted_on` (IST date) and `status` to `done`, delete the item's media folder, commit and push to `main`.
6. When the queue is empty, report it and wait for new videos (do not invent content without the owner).

## Rules
- Two tracks per day: ONE short and ONE long. Take the first not-done item of each kind. Skip a kind if an item of that kind already has `posted_on` equal to today's IST date.
- Days 56–58 were already posted to Instagram manually on 2026-12-15, so they go to YouTube only.
- Long videos go to YouTube ONLY. Never post a long video to Instagram. Shorts go to YouTube Shorts + Instagram Reels.
