// weshbyte-img: free picture generator on Cloudflare Workers AI (FLUX.1 schnell).
// Only GitHub Actions runs of fareslaggoun7/weshbyte-media on main may call it:
// each request carries a short-lived GitHub OIDC token, checked here. No shared secret.
const ISS = "https://token.actions.githubusercontent.com";
const JWKS_URL = ISS + "/.well-known/jwks";
const AUD = "weshbyte-img";
const REPO = "fareslaggoun7/weshbyte-media";
const MODEL = "@cf/black-forest-labs/flux-1-schnell";

const enc = new TextEncoder(), dec = new TextDecoder();
function b64ToBytes(s) {
  s = s.replace(/-/g, "+").replace(/_/g, "/");
  while (s.length % 4) s += "=";
  const bin = atob(s), u = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
  return u;
}

async function verify(token) {
  const p = token.split(".");
  if (p.length !== 3) return null;
  const h = JSON.parse(dec.decode(b64ToBytes(p[0])));
  if (h.alg !== "RS256") return null;
  const jwks = await (await fetch(JWKS_URL, { cf: { cacheTtl: 3600 } })).json();
  const k = (jwks.keys || []).find((x) => x.kid === h.kid);
  if (!k) return null;
  const key = await crypto.subtle.importKey("jwk", { kty: k.kty, n: k.n, e: k.e },
    { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64ToBytes(p[2]),
    enc.encode(p[0] + "." + p[1]));
  if (!ok) return null;
  const c = JSON.parse(dec.decode(b64ToBytes(p[1])));
  const now = Date.now() / 1000;
  if (c.iss !== ISS || c.aud !== AUD || c.repository !== REPO) return null;
  if (c.ref !== "refs/heads/main" || !(c.exp > now)) return null;
  return c;
}

export default {
  async fetch(req, env) {
    if (req.method !== "POST") return new Response("weshbyte-img", { status: 200 });
    const auth = req.headers.get("authorization") || "";
    const claims = auth.startsWith("Bearer ") ? await verify(auth.slice(7)).catch(() => null) : null;
    if (!claims) return new Response("forbidden", { status: 403 });
    let b;
    try { b = await req.json(); } catch { return new Response("bad json", { status: 400 }); }
    const prompt = String(b.prompt || "").slice(0, 2048);
    if (!prompt) return new Response("no prompt", { status: 400 });
    const input = { prompt, steps: Math.min(8, Math.max(1, parseInt(b.steps || 4, 10) || 4)) };
    if (Number.isInteger(b.seed)) input.seed = b.seed;
    let out;
    try { out = await env.AI.run(MODEL, input); }
    catch (e) { return new Response("ai error: " + String(e && e.message || e).slice(0, 300), { status: 429 }); }
    if (!out || !out.image) return new Response("no image", { status: 502 });
    return new Response(b64ToBytes(out.image), { headers: { "content-type": "image/jpeg" } });
  },
};
