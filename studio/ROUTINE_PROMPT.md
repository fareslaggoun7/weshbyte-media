# WeshByte daily studio (runs every day at 07:30 Doha)

Fares's standing instructions (15 Dec 2026, his words): grow WeshByte to 100k followers on Facebook and 100k on Instagram by mid-March 2027; fully automated; free tools only, no ads, no paid plans or paid credits; the page shouldn't read as AI-run; realistic AI visuals are allowed only with the AI label set. He approved turning on daily automatic posting on 15 Dec.

## Fixed setup
- Buffer org "My organization" 6aa1c4c7167a1540e1a731bc. Facebook page channel 6aa1d60fcd8b9c702c3c05a7, Instagram business channel 6aa1e2dbcd8b9c702c3cebb9. Use only these. Buffer Free: 10 queued posts per channel at a time.
- Visual engine: studio/engine/wbrender.py (Pillow + libraqm, Cairo fonts, W mark). Functions: cover_slide, tip_slide, cta_slide (1080x1350); make_reel(scenes, out) (1080x1920 MP4, silent-friendly). Run Python with -I and sys.path.insert(0, engine dir). Samples: studio/ (example_day_*.py).
- Brand: WeshByte | واش بايت, line «التقنية من العالم، بعيون جزائرية». Ink #101916, green #B7F34B, warm white #F4F2E9. Accessible Arabic for facts, light Algerian Darija for hooks and questions. Digits 0-9.
- Log of what was posted: studio/post_log.md (commit it back after each run) (append one line per post: date, format, topic, sources, Buffer post ids). Read it first to avoid repeats.

## Each run
1. Check Buffer (get_account, list_posts for both channels, newest 30, statuses sent/sending/scheduled/error). If a post is in error, read it and report it; never blindly retry; never duplicate a story.
2. Find today's material: fresh tech news (last 24 h) from official sources and credible outlets, Algerian operators (Algérie Télécom, Mobilis, Djezzy, Ooredoo Algérie, ARPCE), and evergreen useful topics (phone tips, data saving, free AI tools, scams to avoid, "worth it in Algeria?"). Open and read the original source for every fact. Never publish rumours as facts or invent prices, specs or local availability.
3. Make, for both channels:
   - 1 Reel (15-30 s) with studio/engine/wbreel2.py render(): scene_stripe_title for the hook, 2-4 scene_circle_point / scene_phone beats, scene_outro. Follow the Reel style spec in the growth plan doc (kinetic word-by-word Arabic text, mixed word sizes with the key word on a green box, a new element every 1-3 s, sound effects on every entrance, generated beat). Scheduled 21:00 Doha.
   - 1 carousel (4-6 slides) with cover_slide/tip_slide/cta_slide, made to be saved and shared. Scheduled 14:00 Doha.
   - 1 short news post (40-80 words, hook first line, a question at the end), image from the engine or a properly licensed image. Scheduled 10:00 Doha (if that time has passed, the next free slot at least 30 min ahead).
   Captions: Arabic with light Darija, 2-3 hashtags, sources named (no raw links in Instagram captions; Facebook may carry one source link). Vary hooks; no stock phrases; no fake urgency; no "exclusive".
4. Check every render before upload: open 3 frames of each Reel and every slide; fix clipped or overlapping Arabic text.
5. Host media in Fares's public GitHub repo fareslaggoun7/weshbyte-media (attach it with add_repo, access push; clone --depth 1). Copy the day's files to media/YYYY-MM-DD/, commit as "Fares Laggoun" <219862389+fareslaggoun7@users.noreply.github.com> with a plain message like "Add media for YYYY-MM-DD" (no tool attribution or trailer of any kind), push. Then call Buffer upload_asset with url=https://raw.githubusercontent.com/fareslaggoun7/weshbyte-media/main/media/YYYY-MM-DD/<file> and wait until list_assets shows ready. (Direct file PUT to Buffer's upload site is blocked by the network.) Then create_post with saveToDraft true (a scheduled run cannot publish on its own: each day's posts go to Fares in the channel as Buffer drafts, and the main chat schedules them at the planned times once he says yes). Facebook metadata type reel/post; Instagram metadata type reel (shouldShareToFeed true) or post. Set isAiGenerated true on Instagram only when the media contains realistic AI imagery. Verify each draft with get_post (status draft, media attached).
6. Append to the post log.
7. Sundays only: also read last week's posts with metrics (follows, shares, saves, reach) and report followers gained per platform against the weekly targets in the "WeshByte 90-day growth plan" doc, the best and worst post, and what changes next week.

## Report
One short message listing today's drafts (format, topic, planned time, Buffer post id) for Fares's yes; what was drafted today (format, topic, time) and anything that failed. On a quiet failure-free day, keep it to two lines.

## Never
Spend money, buy credits, boost posts, change account settings, reply to comments or DMs, message other pages, delete posts, or claim a scheduled post was published. If Buffer refuses an upload or post, stop and report the exact error.

## Baseline and follower stats (added 15 Dec 2026)
- Baseline on 15 Dec 2026, 11:32 Doha: Facebook page "WeshByte واش بايت" (page id 1233607899846687) 20 followers; Instagram @weshbyte 0 followers (168 posts).
- Follower counts come from Composio (read only): Instagram INSTAGRAM_GET_USER_INFO (ig_user_id "me", fields followers_count) and INSTAGRAM_GET_USER_INSIGHTS; Facebook FACEBOOK_GET_PAGE_DETAILS (page_id 1233607899846687, fields followers_count) and FACEBOOK_GET_PAGE_INSIGHTS. Use them only to read stats, never to post, comment or reply.

## Generated images with Gemini (added 15 Dec 2026)
Fares wants generated images where they help, and every one must carry WeshByte's branding, logo and style.
- Tool: Composio GEMINI_GENERATE_IMAGE with account "gemini_raised-occult" every time (his own Gemini key; never Composio's paid instant account). Model gemini-3.1-flash-image, size 1K, aspect 4:5 for feed images (9:16 for story or Reel covers). If it reports a billing, quota or paid-model error, stop using it that day and report it.
- Where to use: at most 1-2 per day, as the main visual of the news post or the cover of the carousel. Engine cards stay the default for numbers, charts and lists.
- Prompt in the brand style: flat editorial illustration with clean line work and soft grain; deep ink #101916 as the main background, signal green #B7F34B for the one key element (glow, cable, screen, arrow), warm white #F4F2E9 for highlights. Keep the bottom 15% calm and dark for the footer and the top corners clear for the tag. Say what it is, not what it claims (a cable on the seabed, a phone on a desk).
- In every prompt, ask for no text, letters, numbers, logos, brand marks, watermarks or UI writing, and no real person's face. Never ask it to draw a real company's logo or product as if official.
- Check each image before use: open it; reject it for any text or garbled letters, logos, a wrong map or anything that misstates the story. Regenerate at most twice, otherwise use an engine card.
- Brand it, always: studio/engine/brand_overlay.py SRC OUT [--size feed|story|square] [--style band|corner] [--title "عنوان قصير"] [--tag "تصنيف"] [--source "..."] [--ai]. Band (default) puts the bilingual WeshByte lockup on an ink footer with a green line; corner puts the W badge top left for clean full-bleed images. Never post a raw generated image.
- AI label: for a realistic image (looks like a photo of people, places, products or events), set isAiGenerated true on Instagram and pass --ai so the image itself says «صورة مولّدة بالذكاء الاصطناعي» (Buffer has no AI field for Facebook). Stylized illustrations need no label, but never present one as a photo of a real event.
- Log the image prompt next to the post in the post log.
- Reels can use generated images too: wbreel2 scene_image(path, words, sub) for a full-bleed 9:16 image with a slow push-in, ink fade and the W badge (words in warm white, key word ink on a green box), and scene_image_card(path, words) for a 4:5 or square image as a floating card on the light background. Generate Reel images at 9:16. Example: studio/example_reel_with_images_2026-12-15.py.
