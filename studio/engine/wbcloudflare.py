"""Free pictures for the studio from Cloudflare Workers AI (FLUX.1 schnell).

How it works: this script pushes a request file to studio/img_requests/ in the
weshbyte-media repo. The GitHub Actions job "weshbyte-img" asks the owner's private
Cloudflare Worker for each picture (only this repo's Actions runs on main may call it),
commits the JPEGs under media/, and writes a result to studio/img_done/. This script
waits for that result with git pull. No key or token is needed anywhere.

Use (repo cloned, git identity set, studio/engine on sys.path):
    from wbcloudflare import generate, branded
    res = generate([{"out": "media/gen/2026-12-17/cable.jpg", "prompt": "..."}], repo=REPO)
    branded(REPO + "/media/gen/2026-12-17/cable.jpg", "out.jpg", size="feed", title="...")

Ask for all of the day's pictures in ONE generate() call (one job run, about 1-2 min).
Limits: about 55 pictures a day on the free plan (172.8 of 10,000 daily neurons each).
FLUX.1 schnell returns a 1024x1024 JPEG; brand() crops it to feed/story size.
"""
import json, os, subprocess, time

from brand_overlay import brand

# Added to every prompt: the house style, and no text/logos/faces (Meta label rules,
# and the model draws text badly).
STYLE = (" Cinematic editorial photo-illustration, natural realistic colours, dark moody "
         "shadows, a single small touch of lime green light, clean composition, high detail. "
         "No text, no letters, no numbers, no logos, no brand marks, no watermarks, "
         "no human faces.")


def _git(*args, cwd="."):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def generate(items, repo=".", timeout=600, add_style=True):
    """items: [{"out": "media/....jpg", "prompt": str, "seed": int?}]. Returns the results list."""
    reqs = []
    for it in items:
        it = dict(it)
        if add_style:
            it["prompt"] = it["prompt"].rstrip(". ") + "." + STYLE
        reqs.append(it)
    name = time.strftime("%Y%m%d-%H%M%S") + "-%d.json" % os.getpid()
    path = os.path.join(repo, "studio/img_requests", name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump({"items": reqs}, open(path, "w"), indent=1, ensure_ascii=False)
    _git("add", "studio/img_requests/" + name, cwd=repo)
    _git("commit", "-q", "-m", "Request pictures", cwd=repo)
    for i in range(5):
        try:
            _git("pull", "-q", "--rebase", cwd=repo)
            _git("-c", "push.negotiate=true", "push", "-q", cwd=repo)
            break
        except subprocess.CalledProcessError:
            time.sleep(5)
    else:
        raise RuntimeError("could not push the picture request")
    done = os.path.join(repo, "studio/img_done", name)
    t_end = time.time() + timeout
    while time.time() < t_end:
        time.sleep(20)
        try:
            _git("pull", "-q", "--rebase", cwd=repo)
        except subprocess.CalledProcessError:
            continue
        if os.path.exists(done):
            return json.load(open(done))["results"]
    raise TimeoutError("no picture result after %ds (check the repo's Actions tab)" % timeout)


def branded(raw, out, **kw):
    """Apply the WeshByte overlay (logo, colours, footer) to a generated picture."""
    return brand(raw, out, **kw)
