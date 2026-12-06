"""Side-by-side proof: the original screen recording next to the rebuild."""
import base64, json, pathlib

here = pathlib.Path(__file__).parent.parent
X = json.loads((here/"assets/sfg_x.json").read_text())

def b64(p, mime):
    return "data:%s;base64,%s" % (mime, base64.b64encode((here/p).read_bytes()).decode())

VID = {"C": b64("assets/gen/clumpy_full.mp4", "video/mp4"),
       "D": b64("assets/gen/diffuse_full.mp4", "video/mp4")}

# every value here is the task's own, out of spatial_search/gameConfig.js
FOOD, AGENT, BG = "#7B96F9", "#FFFF00", "#000000"   # COLORS
DOT  = 1.5          # VISUALS.RESOURCE_RADIUS
AG   = 10.0         # VISUALS.AGENT_SIZE
VB   = 600          # GRID.SIZE * GRID.CELL_SIZE
SIZE = 430

def arena(key, size=SIZE):
    g = X[key]
    dur = g["dur"]
    dots = "".join(
        '<circle class="fd" cx="%.1f" cy="%.1f" style="animation-delay:%.2fs"/>'
        % (x, y, p/100*dur)
        for x, y, p in g["d"])
    tri = "M 0 %g L %g %g L %g %g Z" % (-AG, -AG*0.6, AG*0.6, AG*0.6, AG*0.6)
    return ('<div class="sfgx" style="width:%dpx;height:%dpx">'
            '<svg viewBox="0 0 %d %d">'
            '<g fill="%s">%s</g>'
            '<g class="fg k%s"><g class="ag" transform="scale(1)">'
            '<path d="%s" fill="%s"/></g></g>'
            '</svg></div>') % (size, size, VB, VB, FOOD, dots, key, tri, AGENT)

KF = "".join("@keyframes sfg%s{%s}" % (k, X[k]["k"]) for k in ("C", "D"))
KF += "".join("@keyframes key%s%s{%s}" % (k, n.upper(), X[k]["k" + n])
              for k in ("C", "D") for n in ("l", "r"))
DUR = "".join(".fg.k%s{animation:sfg%s %.1fs linear 1 forwards}" % (k, k, X[k]["dur"])
              for k in ("C", "D"))
DUR += "".join(".keys.k%s .cap.%s{animation:key%s%s %.1fs step-end 1 forwards}"
               % (k, n, k, n.upper(), X[k]["dur"])
               for k in ("C", "D") for n in ("l", "r"))

def caps(key):
    return ('<div class="keys k%s">'
            '<div class="cap l"><span>&larr;</span></div>'
            '<div class="cap r"><span>&rarr;</span></div>'
            '</div>') % key

HTML = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Slide 8 Rebuild</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;800&display=swap" rel="stylesheet">
<style>
:root{--bg:#F4F5F7;--card:#FFFFFF;--ink:#14161A;--mut:#5C6470;--line:#E3E6EB;--acc:#5B5BD6}
:root:not([data-theme="light"]){}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --bg:#0E1013;--card:#171A1F;--ink:#F2F4F7;--mut:#9BA3AF;--line:#272B32;--acc:#9B9BF0}}
:root[data-theme="dark"]{--bg:#0E1013;--card:#171A1F;--ink:#F2F4F7;--mut:#9BA3AF;--line:#272B32;--acc:#9B9BF0}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:1040px;margin:0 auto;padding:56px 16px 90px}
h1{font-size:34px;font-weight:800;letter-spacing:-.02em;margin:0 0 10px}
.lede{color:var(--mut);font-size:16px;line-height:1.6;margin:0 0 40px;max-width:70ch}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;
  padding:26px;margin:0 0 26px}
h2{font-size:13px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;
  color:var(--acc);margin:0 0 18px}
.pair{display:flex;gap:26px;flex-wrap:wrap;justify-content:center}
.one{text-align:center}
.lab{font-size:12px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;
  color:var(--mut);margin:0 0 10px}
video{width:%(SZ)dpx;height:%(SZ)dpx;object-fit:cover;object-position:center 56%%;
  border-radius:14px;background:#000;display:block}
.sfgx{position:relative;border-radius:14px;overflow:hidden;background:%(BG)s}
.sfgx svg{position:absolute;inset:0;width:100%%;height:100%%}
.fd{opacity:0;animation:fdp .01s linear 1 forwards;r:var(--dr,1.5px)}
@keyframes fdp{to{opacity:1}}
.fg{transform-box:view-box}
.keys{display:flex;gap:14px;justify-content:center;margin:16px 0 0;
  --capbg:var(--card);--capfg:var(--mut);--capedge:var(--line);
  --capon:#FAFF1F;--capink:#14161A}
.cap{width:64px;height:52px;border-radius:12px;border:1px solid var(--line);
  display:flex;align-items:center;justify-content:center;
  background:var(--capbg);color:var(--capfg);box-shadow:0 3px 0 var(--capedge)}
.cap span{font-size:22px;line-height:1}
%(KF)s
%(DUR)s
table{width:100%%;border-collapse:collapse;font-size:14px}
td,th{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--mut);font-weight:700}
td:first-child{font-weight:600;white-space:nowrap}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.92em;
  background:var(--bg);padding:1px 5px;border-radius:5px}
.btn{display:inline-block;border:1px solid var(--line);background:transparent;color:var(--ink);
  font:inherit;font-size:13px;font-weight:600;padding:9px 16px;border-radius:999px;cursor:pointer}
.foot{color:var(--mut);font-size:13px;margin-top:14px}
@media(max-width:980px){video,.sfgx{width:min(92vw,430px)!important;height:min(92vw,430px)!important}}
.zoom{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:0 0 18px}
.zoom b{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin-right:4px}
.zb{border:1px solid var(--line);background:transparent;color:var(--ink);font:inherit;
  font-size:13px;font-weight:600;padding:7px 14px;border-radius:999px;cursor:pointer}
.zb[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:#fff}
</style></head><body><div class="wrap">
<h1>Slide 8, rebuilt from the recordings</h1>
<p class="lede">The recording is on the left of each pair. On the right is your own
round, played in the Spatial Search Recorder, which runs the task's own loop over the
task's own maps. Nothing here is inferred: the heading is the heading the game held, the
dots are the resources you collected and the arrow keys are the keys you pressed.</p>

<div class="card"><h2>Clumpy</h2><div class="pair">
<div class="one"><p class="lab">Recording</p><video id="vc" src="%(VC)s" muted loop playsinline></video></div>
<div class="one"><p class="lab">Rebuilt &middot; %(NC)d collected</p>%(AC)s%(KC)s</div>
</div></div>

<div class="card"><h2>Diffuse</h2><div class="pair">
<div class="one"><p class="lab">Recording</p><video id="vd" src="%(VD)s" muted loop playsinline></video></div>
<div class="one"><p class="lab">Rebuilt &middot; %(ND)d collected</p>%(AD)s%(KD)s</div>
</div></div>

<div class="zoom"><b>Mark size</b>
<button class="zb" aria-pressed="true" onclick="zoom(this,1)">1&times; as in the game</button>
<button class="zb" onclick="zoom(this,2)">2&times;</button>
<button class="zb" onclick="zoom(this,3)">3&times;</button>
<button class="zb" onclick="zoom(this,4)">4&times;</button>
<button class="btn" onclick="replay()">Replay both</button></div>
<p class="foot" style="margin:-8px 0 26px">Positions, speeds and timing never change: this
only scales the resource dot and the agent, both of which are a couple of pixels on a
600 pixel canvas and can vanish on a narrow screen. Pick the one that reads from the
back of the room and I will set the slide to it.</p>

<div class="card"><h2>What was measured off the recording</h2>
<table>
<tr><th>Setting</th><th>Where it comes from</th><th>Value</th></tr>
<tr><td>Rounds</td><td>Played by hand in the recorder</td><td>Clumpy map 1, 368 collected; diffuse map 1, 146 collected; 60 s each</td></tr>
<tr><td>Speed</td><td><code>PHYSICS.BASE_SPEED</code></td><td>1.2 px a frame at 60 fps, so 72 px a second</td></tr>
<tr><td>Explore : exploit</td><td><code>exploit_speed_ratio</code></td><td><code>1:0.8</code>, so 57.6 px a second within 25 px of a resource</td></tr>
<tr><td>Turn rate</td><td><code>PHYSICS.ROTATION_SPEED</code></td><td>5 degrees a frame, so 300 degrees a second while a key is held, and nothing turns faster</td></tr>
<tr><td>Canvas and grid</td><td><code>GRID</code></td><td>200 by 200 cells of 3 px, a 600 px canvas, wrapping on both axes</td></tr>
<tr><td>Resource</td><td><code>VISUALS.RESOURCE_RADIUS</code>, <code>HIT_RADIUS</code></td><td>Drawn at 1.5 px, collected within 6 px</td></tr>
<tr><td>Agent</td><td><code>VISUALS.AGENT_SIZE</code></td><td>10 px, tip at (0, -10), base at (&plusmn;6, +6)</td></tr>
<tr><td>Colours</td><td><code>COLORS</code></td><td><code>#000000</code> canvas, <code>#FFFF00</code> agent, <code>#7B96F9</code> collected</td></tr>
<tr><td>Uncollected</td><td><code>show_uncollected_dots</code></td><td>Off, as in the recording: the player cannot see what they have not found</td></tr>
<tr><td>Maps</td><td><code>csv_resources/*_1.csv</code></td><td>1,200 resources. Clumpy puts them in three clusters of about 390, each 69 px across; diffuse scatters all 1,200</td></tr>
<tr><td>Sampling</td><td><code>PHYSICS.SAMPLE_INTERVAL</code></td><td>100 ms, one keyframe each</td></tr>
</table>
<p class="foot">Sixty seconds in each arena, map 1 in both. In the clumpy arena you
collected 368 and your heading turned sixteen full times. In the diffuse arena you
collected 146 and it turned under five. That is Hills, Todd and Goldstone's result in
your own hands: the same person, the same controls, and the environment alone decides
whether the search is a spiral or a line. The clumpy round shows it in the shape too,
one cluster taken almost clean, against a diffuse round whose dots trail the whole path
you walked.</p>
</div>
</div>
<script>
function zoom(btn,k){
  document.querySelectorAll('.zb').forEach(function(b){b.setAttribute('aria-pressed', b===btn)});
  document.documentElement.style.setProperty('--dr', (1.5*k)+'px');
  document.querySelectorAll('.ag').forEach(function(g){g.setAttribute('transform','scale('+k+')')});
}
function replay(){
  document.querySelectorAll('video').forEach(function(v){v.currentTime=0;v.play()});
  document.querySelectorAll('.fd,.fg,.cap').forEach(function(e){
    var a=e.style.animationName; e.style.animationName='none';
    void e.offsetWidth; e.style.animationName=a||'';
  });
}
addEventListener('load',function(){
  document.querySelectorAll('video').forEach(function(v){
    v.currentTime=1.6; v.playbackRate=1; v.play().catch(function(){});
    v.addEventListener('ended',function(){});
  });
});
</script></body></html>""" % {
    "SZ": SIZE, "BG": BG, "KF": KF, "DUR": DUR,
    "VC": VID["C"], "VD": VID["D"],
    "AC": arena("C"), "AD": arena("D"),
    "KC": caps("C"), "KD": caps("D"),
    "NC": X["C"]["t"], "ND": X["D"]["t"]}

out = here/"mocks/pub/sfgx.html"
out.write_text(HTML)
print(out, out.stat().st_size//1024, "KB")
