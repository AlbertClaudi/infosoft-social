"""Make a 1080x1080 (square) animated video with music, same content as the reel.
Usage: python3 make_square.py brand OUT_DIR  -> OUT_DIR/<brand>_1080x1080.mp4"""
import asyncio, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
from gen_illustrated import POSTS, ILLUS, CSS, brand_html
SECS, FPS = 12, 30
k, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
v = dict(POSTS[k]); v.setdefault("h1size","76px")
anim = """
@keyframes up{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes pop{0%{opacity:0;transform:scale(.6)}70%{opacity:1;transform:scale(1.04)}100%{opacity:1;transform:scale(1)}}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
@keyframes glowp{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
.brand{animation:fade .6s .2s both}.tag{animation:up .6s .5s both}
h1 span{display:block;animation:up .7s both}
li{animation:up .5s both}
.glow{animation:glowp 4s ease-in-out infinite}
.art{animation:pop .9s 3.2s both}.art svg{width:100%;height:100%;animation:float 4s 4.2s ease-in-out infinite}
.url{animation:up .6s 4.6s both, pulse 1.6s 5.4s ease-in-out infinite;transform-origin:left center}"""
h1 = "".join(f'<span style="animation-delay:{0.8+i*0.25:.2f}s">{l}</span>' for i,l in enumerate(v["head"].split("<br>")))
items = "".join(f'<li style="animation-delay:{1.9+i*0.35:.2f}s">{t}</li>' for i,t in enumerate(v["items"]))
html = f"""<html><head><style>{CSS % v}{anim}</style></head><body>
<div class="glow"></div><div class="art">{ILLUS[k]}</div>
<div class="wrap"><div class="brand">{brand_html(k, v, 64)}</div>
<div class="tag">{v['tag']}</div><h1>{h1}</h1><ul>{items}</ul>
<div class="foot"><div class="url">{v['url']} →</div></div></div></body></html>"""
async def main():
    fr = f"/tmp/sqframes_{k}"; os.makedirs(fr, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1080})
        await pg.set_content(html); await pg.wait_for_timeout(300)
        for f in range(SECS*FPS):
            await pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={f*1000/FPS}}})")
            await pg.screenshot(path=f"{fr}/{f:04d}.jpg", type="jpeg", quality=92)
        await b.close()
    wav = f"/tmp/{k}_sq.wav"
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "music.py"), wav, str(SECS), "calm", str(sum(map(ord,k))%7)], check=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{fr}/%04d.jpg","-i",wav,"-c:v","libx264","-preset","veryfast","-crf","20",
        "-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",f"{out}/{k}_1080x1080.mp4"], check=True)
asyncio.run(main())
