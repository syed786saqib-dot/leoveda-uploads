#!/usr/bin/env python3
"""Leoveda video builder (OpenMotion / HyperFrames engine).

  python3 leo.py scripts/<id>.json            # TTS + project + render
  python3 leo.py scripts/<id>.json --no-render  # only build the HyperFrames project

Script JSON: {id, format: short|long, beats:[...]}. See README.md for beat types.
Output: out/<id>/<id>.mp4 and work/<id>/ (an editable HyperFrames/OpenMotion project).
"""
import asyncio, hashlib, html, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VOICE = "hi-IN-MadhurNeural"
GAP = 0.32  # pause after each beat (s)


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw).stdout


def dur(p):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).strip())


# ---------------- TTS ----------------
def _fix_certs():
    try:
        import certifi
        c = Path(certifi.where())
        if "CCR-PROXY-CA" not in c.read_text() and Path("/root/.ccr/ca-bundle.crt").exists():
            with c.open("a") as f:
                f.write("\n# CCR-PROXY-CA\n" + Path("/root/.ccr/ca-bundle.crt").read_text())
    except Exception:
        pass


async def _tts(text, out, rate):
    import edge_tts
    c = edge_tts.Communicate(text, VOICE, rate=rate, proxy=os.environ.get("HTTPS_PROXY"))
    tmp = out.with_suffix(".part")
    with tmp.open("wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
    if tmp.stat().st_size < 1000:
        raise RuntimeError("empty audio")
    tmp.rename(out)


def tts(text, rate, cache):
    key = hashlib.sha1(f"{VOICE}|{rate}|{text}".encode()).hexdigest()[:16]
    out = cache / f"{key}.mp3"
    if out.exists():
        return out
    for i in range(20):
        try:
            asyncio.run(_tts(text, out, rate))
            return out
        except Exception as e:
            print(f"  tts retry {i+1}: {str(e)[:60]}", flush=True)
            time.sleep(2 + min(i, 8) * 1.5)
    raise SystemExit("TTS failed: " + text[:60])


# ---------------- HTML ----------------
def rich(s):
    """'Text with *highlight*' -> word spans; *...* words get .hl"""
    out, hl = [], False
    for part in re.split(r"(\*)", s or ""):
        if part == "*":
            hl = not hl
            continue
        for k, w in enumerate(part.split()):
            if k == 0 and out and not part[:1].isspace() and re.fullmatch(r"[^\w]+", w):
                out[-1] = out[-1][:-7] + html.escape(w) + "</span>"  # glue punctuation to the previous word
                continue
            out.append(f'<span class="w{" hl" if hl else ""}">{html.escape(w)}</span>')
    return " ".join(out)


def beat_html(i, b, fmt):
    t = b.get("type", "beat")
    tag = b.get("tag")
    kick = f'<div class="kicker pop" data-at="0">{html.escape(tag)}</div>' if tag else ""
    if t == "chapter":
        return (f'<div class="beat chapter" data-hf-id="b{i}"><div class="chnum">{b["n"]}</div>'
                f'<div class="kicker pop" data-at="0">{html.escape(b.get("label","WAJAH"))} {b["n"]}/{b.get("of",8)}</div>'
                f'<div class="head">{rich(b["title"])}</div></div>')
    if t == "list":
        items = b["items"]
        step = max(0.5, (b["dur"] - 0.8) / max(1, len(items)))
        lis = "".join(f'<li class="pop" data-at="{0.5 + k*step:.2f}"><span class="tick">✓</span><span>{rich_plain(x)}</span></li>' for k, x in enumerate(items))
        return f'<div class="beat list" data-hf-id="b{i}">{kick}<div class="head">{rich(b.get("show",""))}</div><ul>{lis}</ul></div>'
    if t == "stat":
        v = b["value"]
        return (f'<div class="beat stat" data-hf-id="b{i}">{kick}<div class="count" data-v="{v}" data-suf="{html.escape(b.get("suf",""))}">0</div>'
                f'<div class="head">{rich(b.get("show",""))}</div></div>')
    if t == "comments":
        bub = "".join(f'<div class="bubble pop" data-at="{0.6 + k*0.7:.2f}">{html.escape(x)}</div>' for k, x in enumerate(b.get("lines", [])))
        return f'<div class="beat comments" data-hf-id="b{i}"><div class="head">{rich(b.get("show","Comment karo"))}</div><div class="bubbles">{bub}</div></div>'
    if t == "follow":
        return (f'<div class="beat follow" data-hf-id="b{i}"><div class="logo pop" data-at="0">🌿</div>'
                f'<div class="head">{rich(b.get("show","Follow karo"))}</div>'
                f'<div class="handle pop" data-at="0.5">@leoveda_official</div><div class="btn pop" data-at="0.9">FOLLOW</div></div>')
    return f'<div class="beat" data-hf-id="b{i}">{kick}<div class="head">{rich(b.get("show",""))}</div></div>'


def rich_plain(s):
    return re.sub(r"\*([^*]+)\*", r'<b class="hlb">\1</b>', html.escape(s or ""))


CSS_COMMON = """
@font-face{font-family:Pop;src:url(fonts/Poppins-ExtraBold.ttf);font-weight:800}
@font-face{font-family:Pop;src:url(fonts/Poppins-Bold.ttf);font-weight:700}
@font-face{font-family:Pop;src:url(fonts/Poppins-SemiBold.ttf);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:__W__px;height:__H__px;overflow:hidden;background:#070b16}
#root{position:relative;width:100%;height:100%;font-family:Pop,Inter,sans-serif;color:#fff;overflow:hidden;
 background:radial-gradient(ellipse at 50% 60%,#16244a 0%,#0a1024 55%,#05070f 100%)}
.clip{position:absolute;inset:0}
#gl{position:absolute;inset:0;width:100%;height:100%}
#glow{position:absolute;pointer-events:none}
#vign{position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 100%)}
.brand{position:absolute;font-weight:800;letter-spacing:.32em;color:#9fe3b0;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.brand b{color:#fff}
#progbar{position:absolute;left:0;right:0;bottom:0;height:10px;background:rgba(255,255,255,.08)}
#prog{height:100%;background:linear-gradient(90deg,#3ddc84,#ffd23f);transform-origin:0 50%}
.beat{position:absolute;display:none;flex-direction:column;z-index:5}
.head{font-weight:800;line-height:1.12;text-shadow:0 4px 24px rgba(0,0,0,.75),0 2px 4px rgba(0,0,0,.8)}
.w{display:inline-block;will-change:transform}
.hl{color:#ffd23f}
.hlb{color:#ffd23f}
.kicker{align-self:flex-start;background:#e63946;color:#fff;font-weight:700;padding:.18em .7em;border-radius:.5em;letter-spacing:.06em;box-shadow:0 6px 24px rgba(230,57,70,.45)}
.fx{position:absolute;opacity:0;z-index:4;display:flex;align-items:center;justify-content:center;border-radius:50%;font-weight:800}
#fx-warn{background:#ff3b4f;box-shadow:0 0 60px rgba(255,59,79,.8);color:#fff}
#fx-good{background:#21c46b;box-shadow:0 0 60px rgba(61,220,132,.8);color:#fff}
#fx-x{color:#ff3b4f;background:none;text-shadow:0 0 40px rgba(255,59,79,.9);border-radius:0}
.beat.chapter,.beat.follow{align-items:center;justify-content:center;text-align:center;left:0;right:0;top:0;bottom:0;width:auto}
.chapter .kicker{align-self:center;background:#ffd23f;color:#111}
.chnum{position:absolute;font-weight:800;color:rgba(255,210,63,.09);line-height:1}
.list ul{list-style:none;display:flex;flex-direction:column}
.list li{display:flex;align-items:flex-start;font-weight:700;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:.6em;padding:.35em .6em}
.tick{color:#3ddc84;margin-right:.45em;font-weight:800}
.count{font-weight:800;color:#ffd23f;line-height:1;text-shadow:0 6px 40px rgba(255,210,63,.35)}
.bubbles{display:flex;flex-direction:column}
.bubble{align-self:flex-start;background:#fff;color:#111;font-weight:600;border-radius:1em 1em 1em .2em;padding:.4em .8em;box-shadow:0 8px 30px rgba(0,0,0,.4)}
.bubble:nth-child(2){align-self:flex-end;background:#3ddc84;border-radius:1em 1em .2em 1em}
.logo{line-height:1}
.handle{font-weight:800;color:#9fe3b0}
.btn{background:#e63946;color:#fff;font-weight:800;border-radius:.6em;padding:.3em 1.4em;letter-spacing:.1em;box-shadow:0 10px 40px rgba(230,57,70,.6)}
.disc{position:absolute;color:rgba(255,255,255,.45);font-weight:600}
"""

CSS_SHORT = """
.brand{top:70px;left:0;right:0;text-align:center;font-size:34px}
.beat{left:70px;right:70px;top:190px;gap:26px}
.head{font-size:84px}
.kicker{font-size:40px}
#glow{left:90px;top:780px;width:900px;height:900px}
.fx{left:760px;top:830px;width:150px;height:150px;font-size:96px}
#fx-x{left:240px;top:760px;width:600px;height:600px;font-size:600px}
.chnum{font-size:900px;top:300px}
.chapter .head{font-size:110px;padding:0 40px}
.chapter .kicker{font-size:56px;margin-bottom:30px}
.list .head{font-size:72px}
.list ul{gap:22px;margin-top:10px}
.list li{font-size:50px}
.count{font-size:230px}
.stat .head{font-size:72px}
.comments .head{font-size:84px}
.bubbles{gap:26px;margin-top:40px}
.bubble{font-size:46px}
.follow{gap:34px}
.logo{font-size:180px}.follow .head{font-size:80px;padding:0 60px}.handle{font-size:66px}.btn{font-size:64px}
.disc{bottom:40px;left:0;right:0;text-align:center;font-size:26px}
"""

CSS_LONG = """
.brand{top:44px;left:70px;font-size:26px}
.beat{left:110px;width:900px;top:0;bottom:0;justify-content:center;gap:24px}
.head{font-size:66px}
.kicker{font-size:30px}
#glow{left:880px;top:90px;width:900px;height:900px}
.fx{left:1560px;top:170px;width:120px;height:120px;font-size:76px}
#fx-x{left:1100px;top:240px;width:600px;height:600px;font-size:560px}
.chnum{font-size:760px;top:80px}
.chapter .head{font-size:96px;max-width:1500px}
.chapter .kicker{font-size:44px;margin-bottom:24px}
.list{width:1500px}
.list .head{font-size:60px}
.list ul{gap:16px}
.list li{font-size:40px}
.count{font-size:200px}
.stat .head{font-size:60px}
.comments .head{font-size:70px}
.bubbles{gap:20px;margin-top:20px}
.bubble{font-size:38px}
.follow{gap:26px}
.logo{font-size:140px}.follow .head{font-size:70px}.handle{font-size:56px}.btn{font-size:52px}
.disc{bottom:24px;right:40px;font-size:20px}
"""


def page(d):
    W, H = d["W"], d["H"]
    css = (CSS_COMMON + (CSS_SHORT if d["format"] == "short" else CSS_LONG)).replace("__W__", str(W)).replace("__H__", str(H))
    beats = "\n      ".join(beat_html(i, b, d["format"]) for i, b in enumerate(d["beats"]))
    data = json.dumps({k: d[k] for k in ("format", "W", "H", "total")} | {"beats": [
        {k: b.get(k) for k in ("start", "dur", "m", "fx", "p", "type")} for b in d["beats"]]}, ensure_ascii=False)
    disc = html.escape(d.get("disclaimer", "Sirf jaankaari ke liye. Ilaaj ke liye doctor se milein."))
    T = d["total"]
    return f"""<!doctype html>
<html lang="hi">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="lib/gsap.min.js"></script>
    <style>{css}</style>
  </head>
  <body>
    <div id="root" data-hf-id="root" data-composition-id="main" data-start="0" data-duration="{T:.3f}" data-width="{W}" data-height="{H}" data-fps="{d['fps']}">
      <!-- 3D stage (three.js, drawn from hf-seek time) -->
      <div id="glow" data-hf-id="glow"></div>
      <canvas id="gl" class="clip" data-hf-id="gl" data-start="0" data-duration="{T:.3f}" data-track-index="0"></canvas>
      <div id="vign" data-hf-id="vign"></div>
      <div class="fx" id="fx-warn" data-hf-id="fxw">!</div>
      <div class="fx" id="fx-good" data-hf-id="fxg">✓</div>
      <div class="fx" id="fx-x" data-hf-id="fxx">✕</div>
      <div class="brand" data-hf-id="brand">LEO<b>VEDA</b></div>
      <!-- beats -->
      {beats}
      <div class="disc" data-hf-id="disc">{disc}</div>
      <div id="progbar" data-hf-id="progbar"><div id="prog" data-hf-id="prog"></div></div>
      <!-- voiceover: hi-IN-MadhurNeural -->
      <audio id="vo" data-hf-id="vo" src="assets/voice.mp3" data-start="0" data-duration="{T:.3f}" data-track-index="1" data-volume="1"></audio>
    </div>
    <script>window.LEO = {data};</script>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.to({{}}, {{ duration: {T:.3f} }}, 0);
      window.__timelines["main"] = tl;
    </script>
    <script type="module" src="lib/stage.js"></script>
  </body>
</html>
"""


def build(script_path, render=True, workers="auto"):
    S = json.loads(Path(script_path).read_text())
    sid, fmt = S["id"], S.get("format", "short")
    fps = S.get("fps", 30 if fmt == "short" else 24)
    W, H = (1080, 1920) if fmt == "short" else (1920, 1080)
    rate = S.get("rate", "+8%" if fmt == "short" else "+3%")
    work = ROOT / "work" / sid
    cache = ROOT / "work" / "_tts"
    cache.mkdir(parents=True, exist_ok=True)
    _fix_certs()
    if work.exists():
        shutil.rmtree(work)
    (work / "assets").mkdir(parents=True)
    (work / "lib").mkdir()
    shutil.copytree(ROOT / "fonts", work / "fonts")
    for f in ("organs.js", "stage.js"):
        shutil.copy(ROOT / "runtime" / f, work / "lib" / f)
    shutil.copy(ROOT / "node_modules/three/build/three.module.js", work / "lib")
    shutil.copy(ROOT / "node_modules/gsap/dist/gsap.min.js", work / "lib")

    # voice per beat
    t, parts, lst = 0.0, [], work / "concat.txt"
    sil = work / "sil.mp3"
    sh(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(GAP), "-c:a", "libmp3lame", "-b:a", "48k", str(sil)])
    for i, b in enumerate(S["beats"]):
        a = tts(b["tts"], rate, cache)
        d = dur(a)
        b["start"], b["dur"] = round(t, 3), round(d + GAP, 3)
        t += d + GAP
        parts += [f"file '{a}'", f"file '{sil}'"]
        print(f"  beat {i+1}/{len(S['beats'])} {d:.1f}s", flush=True)
    lst.write_text("\n".join(parts))
    sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-ar", "44100", "-ac", "2", "-c:a", "libmp3lame", "-b:a", "160k", str(work / "assets/voice.mp3")])
    total = dur(work / "assets/voice.mp3") + 0.4
    d = {"format": fmt, "W": W, "H": H, "fps": fps, "total": round(total, 3), "beats": S["beats"], "disclaimer": S.get("disclaimer")}
    if fmt == "short" and not S.get("disclaimer"):
        d["disclaimer"] = "Sirf jaankaari ke liye. Ilaaj ke liye doctor se milein."
    (work / "index.html").write_text(page(d))
    (work / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
                                                       "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=1))
    (work / "chapters.json").write_text(json.dumps([{"start": b["start"], "n": b.get("n"), "title": b.get("title")} for b in S["beats"] if b.get("type") == "chapter"], ensure_ascii=False))
    lst.unlink(); sil.unlink()
    print(f"  project: {work}  length {total:.1f}s", flush=True)
    if not render:
        return work
    out = ROOT / "out" / sid
    out.mkdir(parents=True, exist_ok=True)
    mp4 = out / f"{sid}.mp4"
    env = dict(os.environ, HYPERFRAMES_NO_TELEMETRY="1")
    cmd = [str(ROOT / "node_modules/.bin/hyperframes"), "render", str(work), "-o", str(mp4), "--fps", str(fps), "--quality", "standard", "--workers", str(workers)]
    print("  render:", " ".join(cmd), flush=True)
    t0 = time.time()
    p = subprocess.run(cmd, env=env, text=True, capture_output=True)
    (out / "render.log").write_text(p.stdout + p.stderr)
    if p.returncode != 0 or not mp4.exists():
        print((p.stdout + p.stderr)[-3000:])
        raise SystemExit("render failed")
    shutil.copy(work / "chapters.json", out / "chapters.json")
    print(f"  rendered in {time.time()-t0:.0f}s, length {dur(mp4):.1f}s")
    print(f"DONE -> {mp4}", flush=True)
    return mp4


if __name__ == "__main__":
    a = sys.argv[1:]
    w = "auto"
    if "--workers" in a:
        w = a[a.index("--workers") + 1]
    build(a[0], render="--no-render" not in a, workers=w)
