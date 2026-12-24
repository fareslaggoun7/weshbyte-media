"""Runs inside GitHub Actions. Turns studio/img_requests/*.json into pictures.

Request file: {"items": [{"out": "media/gen/2026-12-17/name.jpg", "prompt": "...",
               "steps": 4, "seed": 123}]}   (steps and seed optional)
For each request file NAME.json it writes studio/img_done/NAME.json with one entry per
item ({"out", "ok", "error"}) and deletes the request.
"""
import glob, json, os, time, urllib.request, urllib.error

WORKER = "https://weshbyte-img.weshbyte.workers.dev/"
AUD = "weshbyte-img"
UA = "weshbyte-studio/1.0 (+https://github.com/fareslaggoun7/weshbyte-media)"


def oidc_token():
    url = os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=" + AUD
    req = urllib.request.Request(url, headers={
        "Authorization": "bearer " + os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["value"]


def make(item, token):
    body = {"prompt": item["prompt"], "steps": int(item.get("steps", 4))}
    if isinstance(item.get("seed"), int):
        body["seed"] = item["seed"]
    req = urllib.request.Request(WORKER, data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": "Bearer " + token,
                                          "Content-Type": "application/json",
                                          "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    if not data.startswith(b"\xff\xd8"):
        raise RuntimeError("not a JPEG")
    return data


def main():
    os.makedirs("studio/img_done", exist_ok=True)
    for path in sorted(glob.glob("studio/img_requests/*.json")):
        name = os.path.basename(path)
        try:
            items = json.load(open(path)).get("items", [])
        except Exception as e:
            items, bad = [], str(e)
        else:
            bad = None
        results = []
        token, t0 = None, 0
        for item in items:
            out = item.get("out", "")
            res = {"out": out, "ok": False}
            if not (out.startswith("media/") and out.endswith(".jpg") and ".." not in out):
                res["error"] = "out must be media/....jpg"
                results.append(res)
                continue
            for attempt in range(3):
                try:
                    if token is None or time.time() - t0 > 240:
                        token, t0 = oidc_token(), time.time()
                    data = make(item, token)
                    os.makedirs(os.path.dirname(out), exist_ok=True)
                    open(out, "wb").write(data)
                    res = {"out": out, "ok": True, "bytes": len(data)}
                    break
                except urllib.error.HTTPError as e:
                    res["error"] = "HTTP %s %s" % (e.code, e.read()[:200].decode("utf-8", "replace"))
                    if e.code == 500 and "1101" in res["error"]:
                        res["error"] += " (the Worker threw; usually Workers AI code 4006, the daily free allowance of 10,000 neurons is used up)"
                except Exception as e:
                    res["error"] = str(e)[:200]
                time.sleep(4 * (attempt + 1))
            results.append(res)
            print(json.dumps(res))
        done = {"request": name, "finished": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "results": results}
        if bad:
            done["error"] = "bad request file: " + bad
        json.dump(done, open("studio/img_done/" + name, "w"), indent=1, ensure_ascii=False)
        os.remove(path)


if __name__ == "__main__":
    main()
