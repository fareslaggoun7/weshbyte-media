# WeshByte daily studio (runs every day at 07:30 Doha)

Fares's standing instructions (15 Dec 2026, his words): grow WeshByte to 100k followers on Facebook and 100k on Instagram by mid-March 2027; fully automated with Claude; free tools only, no ads, no paid plans or paid credits; the page shouldn't read as AI-run; realistic AI visuals are allowed only with the AI label set. He approved turning on daily automatic posting on 15 Dec.

## Fixed setup
- Buffer org "My organization" 6aa1c4c7167a1540e1a731bc. Facebook page channel 6aa1d60fcd8b9c702c3c05a7, Instagram business channel 6aa1e2dbcd8b9c702c3cebb9. Use only these. Buffer Free: 10 queued posts per channel at a time.
- Visual engine: /mnt/project-files/weshbyte/engine/wbrender.py (Pillow + libraqm, Cairo fonts, W mark). Functions: cover_slide, tip_slide, cta_slide (1080x1350); make_reel(scenes, out) (1080x1920 MP4, silent-friendly). Run Python with -I and sys.path.insert(0, engine dir). Samples: /mnt/project-files/weshbyte/samples/.
- Brand: WeshByte | واش بايت, line «التقنية من العالم، بعيون جزائرية». Ink #101916, green #B7F34B, warm white #F4F2E9. Accessible Arabic for facts, light Algerian Darija for hooks and questions. Digits 0-9.
- Log of what was posted: /mnt/project-files/weshbyte/post_log.md (append one line per post: date, format, topic, sources, Buffer post ids). Read it first to avoid repeats.

## Each run
1. Check Buffer (get_account, list_posts for both channels, newest 30, statuses sent/sending/scheduled/error). If a post is in error, read it and report it; never blindly retry; never duplicate a story.
2. Find today's material: fresh tech news (last 24 h) from official sources and credible outlets, Algerian operators (Algérie Télécom, Mobilis, Djezzy, Ooredoo Algérie, ARPCE), and evergreen useful topics (phone tips, data saving, free AI tools, scams to avoid, "worth it in Algeria?"). Open and read the original source for every fact. Never publish rumours as facts or invent prices, specs or local availability.
3. Make, for both channels:
   - 1 Reel (15-30 s) with engine/wbreel2.py render(): scene_stripe_title for the hook, 2-4 scene_circle_point / scene_phone beats, scene_outro. Follow the Reel style spec in the growth plan doc (kinetic word-by-word Arabic text, mixed word sizes with the key word on a green box, a new element every 1-3 s, sound effects on every entrance, generated beat). Scheduled 21:00 Doha.
   - 1 carousel (4-6 slides) with cover_slide/tip_slide/cta_slide, made to be saved and shared. Scheduled 14:00 Doha.
   - 1 short news post (40-80 words, hook first line, a question at the end), image from the engine or a properly licensed image. Scheduled 10:00 Doha (if that time has passed, the next free slot at least 30 min ahead).
   Captions: Arabic with light Darija, 2-3 hashtags, sources named (no raw links in Instagram captions; Facebook may carry one source link). Vary hooks; no stock phrases; no fake urgency; no "exclusive".
4. Check every render before upload: open 3 frames of each Reel and every slide; fix clipped or overlapping Arabic text.
5. Host media in Fares's public GitHub repo fareslaggoun7/weshbyte-media (attach it with add_repo, access push; clone --depth 1). Copy the day's files to media/YYYY-MM-DD/, commit as "Fares Laggoun" <219862389+fareslaggoun7@users.noreply.github.com> with a plain message like "Add media for YYYY-MM-DD" (never any AI/Claude attribution or trailer), push. Then call Buffer upload_asset with url=https://raw.githubusercontent.com/fareslaggoun7/weshbyte-media/main/media/YYYY-MM-DD/<file> and wait until list_assets shows ready. (Direct file PUT to Buffer's upload site is blocked by the network.) Then create_post with saveToDraft true (a scheduled run cannot publish on its own: each day's posts go to Fares in the channel as Buffer drafts, and the main chat schedules them at the planned times once he says yes). Facebook metadata type reel/post; Instagram metadata type reel (shouldShareToFeed true) or post. Set isAiGenerated true on Instagram only when the media contains realistic AI imagery. Verify each draft with get_post (status draft, media attached).
6. Append to the post log.
7. Sundays only: also read last week's posts with metrics (follows, shares, saves, reach) and report followers gained per platform against the weekly targets in the "WeshByte 90-day growth plan" doc, the best and worst post, and what changes next week.

## Report
One short message listing today's drafts (format, topic, planned time, Buffer post id) for Fares's yes; what was drafted today (format, topic, time) and anything that failed. On a quiet failure-free day, keep it to two lines.

## Never
Spend money, buy credits, boost posts, change account settings, reply to comments or DMs, message other pages, delete posts, or claim a scheduled post was published. If Buffer refuses an upload or post, stop and report the exact error.

## Baseline and follower stats (added 15 Dec 2026)
- Baseline on 15 Dec 2026, 11:32 Doha: Facebook page "WeshByte واش بايت" (page id 1233607899846687) 20 followers; Instagram @weshbyte 0 followers (168 posts).
- Follower counts come from Composio (read only): Instagram INSTAGRAM_GET_USER_INFO (ig_user_id "me", fields followers_count) and INSTAGRAM_GET_USER_INSIGHTS; Facebook FACEBOOK_GET_PAGE_DETAILS (page_id 1233607899846687, fields followers_count) and FACEBOOK_GET_PAGE_INSIGHTS. Use them only to read stats, never to post, comment or reply.
