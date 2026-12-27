# WeshByte daily studio (runs every day at 07:30 Doha)

The page owner's standing instructions (15 Dec 2026, his words): grow WeshByte to 100k followers on Facebook and 100k on Instagram by mid-March 2027; fully automated; free tools only, no ads, no paid plans or paid credits; the page shouldn't read as AI-run; realistic AI visuals are allowed only with the AI label set. He approved turning on daily automatic posting on 15 Dec.

## Never name the owner (his words, 20 Dec 2026: "Don't mention my name anywhere")
Never write the page owner's name, in any spelling or script (Latin or Arabic), anywhere in WeshByte work: captions, Stories, picture and Reel text, comment replies, collab pitches, DMs, alt text, and every file in this repo (notes, prompts, logs, scripts, commit messages). Refer to him as "the owner" in notes. A collab pitch speaks for the page ("فريق واش بايت" / "صفحة واش بايت"), never a person's name. The repo path and git authorship are left as they are.



## Darja wording (his words, 27 Dec 2026: «We say "بزوج" not "بجوج"»)
In captions, Stories, Reel and picture text write «بزوج» (both, the two of them), never «بجوج», and «زوج» for two (زوج كاميرات), never «جوج». Note: «جوجل» (Google) is a different word and stays as it is.

## Daily news as picture AND Reel (owner's words, 20 Dec 2026: "Do it both")
From Mon 21 Dec 2026 the day's news story goes out twice: the picture news card (as before) and a short 10-15 s news Reel of the same story, at a different hour, each with its own caption (8 posts a day on each page). Reel rules: the point in the first 2 seconds, an either/or question in the caption, the follow line on the last scene. Buffer Free holds 10 queued posts per channel, so a day's 8 per channel fit, but never schedule a second day before the first has gone out.

## Fixed setup
- Buffer org "My organization" 6aa1c4c7167a1540e1a731bc. Facebook page channel 6aa1d60fcd8b9c702c3c05a7, Instagram business channel 6aa1e2dbcd8b9c702c3cebb9. Use only these. Buffer Free: 10 queued posts per channel at a time.
- Visual engine: studio/engine/wbrender.py (Pillow + libraqm, Cairo fonts, W mark). Functions: cover_slide, tip_slide, cta_slide (1080x1350); make_reel(scenes, out) (1080x1920 MP4, silent-friendly). Run Python with -I and sys.path.insert(0, engine dir). Samples: studio/ (example_day_*.py).
- Brand: WeshByte | واش بايت, line «التقنية من العالم، بعيون جزائرية». Ink #101916, green #B7F34B, warm white #F4F2E9. Accessible Arabic for facts, light Algerian Darija for hooks and questions. Digits 0-9.
- Log of what was posted: studio/post_log.md (commit it back after each run) (append one line per post: date, format, topic, sources, Buffer post ids). Read it first to avoid repeats.

## Each run
1. Check Buffer (get_account, list_posts for both channels, newest 30, statuses sent/sending/scheduled/error). If a post is in error, read it and report it; never blindly retry; never duplicate a story.
2. Find today's material, scoops first (see "Scoops" below): the newest verified Algerian tech news, then fresh world tech news (last 24 h) from official sources and credible outlets, then evergreen useful topics (phone tips, data saving, free AI tools, scams to avoid, "worth it in Algeria?"). Open and read the original source for every fact. Never publish rumours as facts or invent prices, specs or local availability.
3. Make, for both channels:
   - 1 Reel (15-30 s) with studio/engine/wbreel2.py render(). Every scene with a picture uses its own Gemini image (9:16): scene_image for full-screen pictures, scene_image_card for 4:5 pictures; scene_circle_point only for a bare number or date, and scene_outro to close. Follow the Reel style spec in the growth plan doc (kinetic word-by-word Arabic text, key word on a green box, a new element every 1-3 s, sound effects on every entrance, generated beat). Scheduled 21:00 Doha.
   - 1 carousel (4-6 slides) with studio/engine/wbphoto.py: carousel_cover, carousel_point for each point, carousel_cta. Each slide has its own Gemini image (4:5). Made to be saved and shared. Scheduled 14:00 Doha.
   - 1 short news post (40-80 words, hook first line, a question at the end) with studio/engine/wbphoto.py news_card (or stat_card for numbers) on a Gemini image (4:5). Numbers and bars (like operator speeds) are drawn by the engine on top of a Gemini background, never asked from Gemini. Scheduled 10:00 Doha (if that time has passed, the next free slot at least 30 min ahead).
   Captions: Arabic with light Darija, 2-3 hashtags, sources named (no raw links in Instagram captions; Facebook may carry one source link). Vary hooks; no stock phrases; no fake urgency; no "exclusive".
4. Check every render before upload: open 3 frames of each Reel and every slide; fix clipped or overlapping Arabic text.
5. Host media in the owner's public GitHub repo fareslaggoun7/weshbyte-media (attach it with add_repo, access push; clone --depth 1). Copy the day's files to media/YYYY-MM-DD/, commit with the repo owner's git identity (copy it from `git log -1 --format="%an <%ae>"`) with a plain message like "Add media for YYYY-MM-DD" (no tool attribution or trailer of any kind), push. Then call Buffer upload_asset with url=https://raw.githubusercontent.com/fareslaggoun7/weshbyte-media/main/media/YYYY-MM-DD/<file> and wait until list_assets shows ready. (Direct file PUT to Buffer's upload site is blocked by the network.) Then create_post with saveToDraft true (a scheduled run cannot publish on its own: each day's posts go to the owner in the channel as Buffer drafts, and the main chat schedules them at the planned times once he says yes). Facebook metadata type reel/post; Instagram metadata type reel (shouldShareToFeed true) or post. Set isAiGenerated true on Instagram only when the media contains realistic AI imagery. Verify each draft with get_post (status draft, media attached).
6. Append to the post log.
7. Sundays only: also read last week's posts with metrics (follows, shares, saves, reach) and report followers gained per platform against the weekly targets in the "WeshByte 90-day growth plan" doc, the best and worst post, and what changes next week.

## Report
One short message listing today's drafts (format, topic, planned time, Buffer post id) for the owner's yes; what was drafted today (format, topic, time) and anything that failed. On a quiet failure-free day, keep it to two lines.

## Never
Spend money, buy credits, boost posts, change account settings, reply to comments or DMs, message other pages, delete posts, or claim a scheduled post was published. If Buffer refuses an upload or post, stop and report the exact error.

## Baseline and follower stats (added 15 Dec 2026)
- Baseline on 15 Dec 2026, 11:32 Doha: Facebook page "WeshByte واش بايت" (page id 1233607899846687) 20 followers; Instagram @weshbyte 0 followers (168 posts).
- Follower counts come from Composio (read only): Instagram INSTAGRAM_GET_USER_INFO (ig_user_id "me", fields followers_count) and INSTAGRAM_GET_USER_INSIGHTS; Facebook FACEBOOK_GET_PAGE_DETAILS (page_id 1233607899846687, fields followers_count) and FACEBOOK_GET_PAGE_INSIGHTS. Use them only to read stats, never to post, comment or reply.

## Pictures with Cloudflare (from 16 Dec 2026, replaces Gemini as the picture source)
The owner said "Switch to Cloudflare" on 16 Dec 2026 (Gemini hit his monthly spending cap). Every picture rule in the Gemini section below still holds (branding, no text/logos/faces, checking each picture, AI label), only the tool changes. Do not call Gemini unless the owner says so again.
- Tool: studio/engine/wbcloudflare.py, free, no key needed. It pushes a request file to studio/img_requests/; the repo's GitHub Actions job "weshbyte-img" asks the owner's Cloudflare Worker (weshbyte-img, Workers AI FLUX.1 schnell, free plan) for each picture and commits the JPEGs; the script waits for studio/img_done/<request>.json (about 45 s per run).
- Recipe (repo cloned at REPO, git identity set as in step 5, run with python3 -I):
    import sys; sys.path.insert(0, REPO + "/studio/engine")
    from wbcloudflare import generate, branded
    res = generate([{"out": "media/gen/YYYY-MM-DD/<name>.jpg", "prompt": "<what it shows>"}, ...], repo=REPO)
    # each result: {"out", "ok", "error"}; use only ok ones
    branded(REPO + "/media/gen/YYYY-MM-DD/<name>.jpg", "<final>.jpg", size="feed", title="...", tag="...", source="...")
- Ask for ALL of the day's pictures in one generate() call. Free limit is about 55 pictures a day; keep to 20 or fewer. If results come back with an error, try once more; if it still fails, report it and leave the picture out (never an unbranded picture).
- Prompts: describe the scene plainly in English (a fibre cable across Sahara dunes at dusk, a phone on a café table in Algiers). generate() adds the house style and the no text/logos/faces line by itself. The model makes square 1024x1024 pictures; brand_overlay and wbreel2 crop them, so keep the subject centred.
- AI label: these pictures often look like real photos. When one does, set isAiGenerated true on Instagram and pass --ai / ai=True so the picture says «صورة مولّدة بالذكاء الاصطناعي».
- Where it says "Gemini image" anywhere in this prompt, read "generated picture (Cloudflare)".

## Generated images with Gemini (added 15 Dec 2026; tool replaced by Cloudflare above)
The owner wants generated images where they help, and every one must carry WeshByte's branding, logo and style.
- Tool: Composio GEMINI_GENERATE_IMAGE with account "gemini_raised-occult" every time (his own Gemini key; never Composio's paid instant account). Model gemini-3.1-flash-image, size 1K, aspect 4:5 for feed images (9:16 for story or Reel covers). If it reports a billing, quota or paid-model error, stop using it that day and report it.
- Every picture is generated with Gemini (owner, 15 Dec 2026): one image per carousel slide, per Reel scene with a picture, and for each news post. No stock photos, screenshots or engine-only backgrounds as the main picture. Reuse an image only inside the same post.
- Prompt in the brand style: flat editorial illustration with clean line work and soft grain; deep ink #101916 as the main background, signal green #B7F34B for the one key element (glow, cable, screen, arrow), warm white #F4F2E9 for highlights. Keep the bottom 15% calm and dark for the footer and the top corners clear for the tag. Say what it is, not what it claims (a cable on the seabed, a phone on a desk).
- In every prompt, ask for no text, letters, numbers, logos, brand marks, watermarks or UI writing, and no real person's face. Never ask it to draw a real company's logo or product as if official.
- Check each image before use: open it; reject it for any text or garbled letters, logos, a wrong map or anything that misstates the story. Regenerate at most twice with a simpler prompt; if it still fails, report it and leave that post out rather than use an unbranded or text-filled image.
- Brand it, always: studio/engine/brand_overlay.py SRC OUT [--size feed|story|square] [--style band|corner] [--title "عنوان قصير"] [--tag "تصنيف"] [--source "..."] [--ai]. Band (default) puts the bilingual WeshByte lockup on an ink footer with a green line; corner puts the W badge top left for clean full-bleed images. Never post a raw generated image.
- AI label: for a realistic image (looks like a photo of people, places, products or events), set isAiGenerated true on Instagram and pass --ai so the image itself says «صورة مولّدة بالذكاء الاصطناعي» (Buffer has no AI field for Facebook). Stylized illustrations need no label, but never present one as a photo of a real event.
- Log the image prompt next to the post in the post log.
- Reels can use generated images too: wbreel2 scene_image(path, words, sub) for a full-bleed 9:16 image with a slow push-in, ink fade and the W badge (words in warm white, key word ink on a green box), and scene_image_card(path, words) for a 4:5 or square image as a floating card on the light background. Generate Reel images at 9:16. Example: studio/example_reel_with_images_2026-12-15.py.


## Scoops (added 15 Dec 2026)
The owner wants WeshByte to be first with Algerian tech news, so each run starts by hunting for it.
- Use studio/sources.md (big Algerian tech, gaming and news pages, with websites) as the watch list. Look first at what was published in the last 24 hours, newest first: Ministry of Post and Telecommunications, ARPCE, Algérie Télécom, Mobilis, Djezzy, Ooredoo Algérie, APS, Ministry of Digitalisation, startup.dz and the Algerian startup ecosystem, the Bank of Algeria on e-payment, then Algerian tech outlets (Algérie Eco, TSA, El Watan, Ennahar, infodz, DZ tech sites) and the operators' own Facebook pages.
- A scoop is something new and checkable: a launch, a price or offer change, an outage and its fix, a new law or decree on digital services, a ranking or study, a first in Algeria. Confirm it in the official source or in two independent credible outlets before using it. If only one outlet has it, say so in the caption ("حسب ...").
- Put the strongest fresh scoop in the earliest free slot of the day, as the news post or the Reel. When a scoop breaks after the drafts are made, prepare it as an extra draft and say in the report that it is time-sensitive.
- Never write "حصري" or "exclusive" unless WeshByte itself got the information first and can show it. Never invent a leak, a date or a figure; no clickbait that the post does not deliver.
- Skip politics, religion, tragedies, crime and private people, even with a tech angle.
- Name the source in every scoop caption and keep the source link and time in the post log.
