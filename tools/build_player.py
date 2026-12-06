"""A playable Spatial Search Game that records what you do.

It is the task's own loop: the constants, the physics and the drawing are
taken straight out of spatial_search/gameConfig.js and GameBoard.js, and the
maps are the task's own csv_resources. Every round is written to the artifact's
database as Movement_sample rows, the same shape the task logs, so a real run
can drive slide 8.
"""
import json, pathlib

here = pathlib.Path(__file__).parent.parent
MAPS = {}
for cond in ("clumpy", "diffuse"):
    for v in (1, 2, 3):
        p = here/"assets/sfg/prod"/("%s_resources_%d.csv" % (cond, v))
        if p.exists():
            rows = p.read_text().strip().split("\n")[1:]
            MAPS["%s%d" % (cond[0], v)] = [[int(a) for a in r.split(",")] for r in rows]
print({k: len(v) for k, v in MAPS.items()})

HTML = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Spatial Search Recorder</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{--bg:#F4F5F7;--card:#FFFFFF;--ink:#14161A;--mut:#5C6470;--line:#E3E6EB;
  --acc:#3F6BF5;--ok:#13874B}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --bg:#0E1013;--card:#171A1F;--ink:#F2F4F7;--mut:#9BA3AF;--line:#272B32;
  --acc:#7C9BFF;--ok:#3FBF78}}
:root[data-theme="dark"]{--bg:#0E1013;--card:#171A1F;--ink:#F2F4F7;--mut:#9BA3AF;
  --line:#272B32;--acc:#7C9BFF;--ok:#3FBF78}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:860px;margin:0 auto;padding:40px 16px 80px}
h1{font-size:30px;font-weight:800;letter-spacing:-.02em;margin:0 0 8px}
.lede{color:var(--mut);font-size:15px;line-height:1.6;margin:0 0 28px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;
  padding:22px;margin:0 0 20px}
h2{font-size:12px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;
  color:var(--mut);margin:0 0 14px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:0 0 12px}
.row b{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);
  min-width:82px}
.pill{border:1px solid var(--line);background:transparent;color:var(--ink);font:inherit;
  font-size:13px;font-weight:600;padding:7px 14px;border-radius:999px;cursor:pointer}
.pill[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:#fff}
.go{background:var(--acc);border:none;color:#fff;font:inherit;font-weight:700;font-size:15px;
  padding:12px 26px;border-radius:999px;cursor:pointer}
.go[disabled]{opacity:.45;cursor:default}
.hud{display:flex;align-items:center;justify-content:space-between;gap:16px;
  background:var(--card);border:1px solid var(--line);border-radius:12px;
  padding:10px 16px;margin:0 auto 14px;max-width:600px;
  font-variant-numeric:tabular-nums}
.hud .r{color:var(--acc);font-weight:800;font-size:12px;letter-spacing:.09em}
.hud .f{color:var(--mut);font-size:14px}
.hud .f b{color:var(--ink);font-weight:800}
.hud .t{color:var(--acc);font-weight:700;font-size:16px;
  font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
.stage{position:relative;width:600px;max-width:100%;aspect-ratio:1;margin:0 auto;
  border-radius:14px;overflow:hidden;background:#000}
canvas{display:block;width:100%;height:100%}
.veil{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
  background:rgba(0,0,0,.55)}
.veil div{background:#fff;color:#14161A;border-radius:12px;padding:18px 26px;
  font-weight:700;font-size:16px;text-align:center;line-height:1.5}
.veil small{display:block;font-weight:500;color:#5C6470;font-size:13px;margin-top:4px}
.keys{display:flex;gap:12px;justify-content:center;margin:16px 0 0}
.cap{width:66px;height:52px;border-radius:12px;border:1px solid var(--line);
  display:flex;align-items:center;justify-content:center;font-size:22px;
  background:var(--card);color:var(--mut);box-shadow:0 3px 0 var(--line)}
.cap.on{background:#FFFF00;color:#14161A;box-shadow:none;transform:translateY(3px)}
.hint{text-align:center;color:var(--mut);font-size:13px;margin:12px 0 0}
table{width:100%;border-collapse:collapse;font-size:14px}
td,th{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line)}
th{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--mut);font-weight:700}
.sm{border:1px solid var(--line);background:transparent;color:var(--ink);font:inherit;
  font-size:12px;font-weight:600;padding:5px 11px;border-radius:999px;cursor:pointer}
.note{color:var(--mut);font-size:13px;line-height:1.6;margin:14px 0 0}
.ok{color:var(--ok);font-weight:700}
@media(max-width:700px){.stage{width:100%}}
</style></head><body><div class="wrap">
<h1>Spatial Search Recorder</h1>
<p class="lede">The task's own loop, its own constants and its own maps, with your hands
on it. Play a round and it is written down the way the task writes it: a movement sample
every 100&nbsp;ms carrying x, y and heading, plus every resource you collected. Those
rows are what slide&nbsp;8 will run on.</p>

<div class="card">
  <div class="row"><b>Condition</b><span id="cond"></span></div>
  <div class="row"><b>Map</b><span id="map"></span></div>
  <div class="row"><b>Round</b><span id="dur"></span></div>
  <div class="row" style="margin:16px 0 0"><button class="go" id="start">Start a round</button>
    <span class="hint" style="margin:0 0 0 10px" id="status"></span></div>
</div>

<div class="hud">
  <span class="r" id="hr">ROUND 1 OF 1</span>
  <span class="f">Found: <b id="hf">0</b> / 1200</span>
  <span class="t" id="ht">0:60</span>
</div>
<div class="stage"><canvas id="cv" width="600" height="600"></canvas>
  <div class="veil" id="veil"><div>Press <b>Start a round</b><small>then steer with &larr; and &rarr;</small></div></div>
</div>
<div class="keys"><div class="cap" id="kl">&larr;</div><div class="cap" id="kr">&rarr;</div></div>
<p class="hint">Hold &larr; or &rarr; to turn. You always move forward, and you slow down
by a fifth while you are on a resource.</p>

<div class="card" style="margin-top:28px">
  <h2>Saved rounds</h2>
  <div id="runs"><p class="note">Nothing recorded yet.</p></div>
  <p class="note">Each saved round goes to this artifact's database, so Claude can read it
  from the session and build the slide from it. <span id="dl"></span></p>
</div>
</div>
<script>
/* ---- the task's constants, from spatial_search/gameConfig.js ---------- */
var CELL=3, CANVAS=600, FRAME=16.67, SAMPLE=100;
var BASE=1.2, RATIO=0.8, ROT=5, DETECT=25, HIT=6;
var R_RADIUS=1.5, AGENT=10;
var C_BG='#000000', C_AG='#FFFF00', C_GOT='#7B96F9';
var MAPS=__MAPS__;

var cfg={cond:'clumpy', map:1, dur:60}, DB=null, DL=null, playing=false;
var cv=document.getElementById('cv'), ctx=cv.getContext('2d');

function chips(host,opts,key,fmt){
  host.innerHTML='';
  opts.forEach(function(o){
    var b=document.createElement('button');
    b.className='pill'; b.textContent=fmt?fmt(o):o;
    b.setAttribute('aria-pressed', cfg[key]===o);
    b.onclick=function(){ if(playing) return; cfg[key]=o;
      [].forEach.call(host.children,function(c){c.setAttribute('aria-pressed',false)});
      b.setAttribute('aria-pressed',true); reset(); };
    host.appendChild(b);
  });
}
chips(document.getElementById('cond'),['clumpy','diffuse'],'cond',
      function(o){return o.charAt(0).toUpperCase()+o.slice(1)});
chips(document.getElementById('map'),[1,2,3],'map',function(o){return 'Map '+o});
chips(document.getElementById('dur'),[30,60,120],'dur',function(o){return o+' s'});

function mapKey(){ return cfg.cond.charAt(0)+cfg.map; }

/* ---- state ------------------------------------------------------------ */
var res=[], live=[], ag=null, keys={left:false,right:false};
var samples=[], marks=[], found=0, t0=0, raf=null, lastF=0, lastS=0;

function reset(){
  var m=MAPS[mapKey()]||[];
  res=m.map(function(p){ return [p[0]*CELL+CELL/2, p[1]*CELL+CELL/2]; });
  live=res.map(function(){return true});
  ag={x:CANVAS/2,y:CANVAS/2,h:90};
  samples=[]; marks=[]; found=0;
  document.getElementById('hf').textContent='0';
  document.getElementById('ht').textContent='0:'+(cfg.dur<10?'0':'')+cfg.dur;
  draw();
}

/* a coarse bucket index so the per-frame scans stay cheap */
var BK=50, grid=null;
function index(){
  grid={};
  res.forEach(function(p,i){
    var k=((p[0]/BK)|0)+','+((p[1]/BK)|0);
    (grid[k]=grid[k]||[]).push(i);
  });
}
function near(x,y,r,all){
  var out=[], gx0=((x-r)/BK)|0, gx1=((x+r)/BK)|0, gy0=((y-r)/BK)|0, gy1=((y+r)/BK)|0;
  for(var a=gx0;a<=gx1;a++) for(var b=gy0;b<=gy1;b++){
    var l=grid[a+','+b]; if(!l) continue;
    for(var i=0;i<l.length;i++){
      var j=l[i]; if(!live[j]) continue;
      var dx=res[j][0]-x, dy=res[j][1]-y;
      if(dx*dx+dy*dy<=r*r){ if(!all) return [j]; out.push(j); }
    }
  }
  return out;
}

/* ---- drawing, as GameBoard.js draws ----------------------------------- */
function draw(){
  ctx.fillStyle=C_BG; ctx.fillRect(0,0,CANVAS,CANVAS);
  ctx.fillStyle=C_GOT;
  for(var i=0;i<marks.length;i++){
    ctx.beginPath(); ctx.arc(marks[i][0],marks[i][1],R_RADIUS,0,6.2832); ctx.fill();
  }
  if(!ag) return;
  ctx.save(); ctx.translate(ag.x,ag.y);
  ctx.rotate(-ag.h*Math.PI/180+Math.PI/2);
  ctx.fillStyle=C_AG; ctx.beginPath();
  ctx.moveTo(0,-AGENT); ctx.lineTo(-AGENT*0.6,AGENT*0.6); ctx.lineTo(AGENT*0.6,AGENT*0.6);
  ctx.closePath(); ctx.fill(); ctx.restore();
}

/* ---- the loop, in GameBoard.js order ---------------------------------- */
function loop(ts){
  var dt=lastF?ts-lastF:FRAME; lastF=ts;
  var exploiting=near(ag.x,ag.y,DETECT,false).length>0;
  var v=BASE*(exploiting?RATIO:1);
  if(keys.left&&!keys.right) ag.h=((ag.h+ROT*(dt/FRAME))%360+360)%360;
  else if(keys.right&&!keys.left) ag.h=((ag.h-ROT*(dt/FRAME))%360+360)%360;
  var r=ag.h*Math.PI/180, d=v*(dt/FRAME);
  ag.x=(ag.x+Math.cos(r)*d+CANVAS)%CANVAS;
  ag.y=(ag.y-Math.sin(r)*d+CANVAS)%CANVAS;
  var hitList=near(ag.x,ag.y,HIT,true);
  for(var i=0;i<hitList.length;i++){
    live[hitList[i]]=false; found++;
    marks.push([res[hitList[i]][0],res[hitList[i]][1],+((ts-t0)/1000).toFixed(2)]);
  }
  if(hitList.length) document.getElementById('hf').textContent=found;
  if(ts-lastS>=SAMPLE){
    lastS=ts;
    samples.push([Math.round(ag.x),Math.round(ag.y),Math.round(ag.h),
                  +((ts-t0)/1000).toFixed(2), keys.left?1:(keys.right?2:0)]);
  }
  var leftS=cfg.dur-(ts-t0)/1000;
  document.getElementById('ht').textContent='0:'+(leftS<10?'0':'')+Math.max(0,Math.ceil(leftS));
  draw();
  if(leftS<=0){ stop(); return; }
  raf=requestAnimationFrame(loop);
}

function start(){
  if(playing) return;
  reset(); index(); playing=true;
  document.getElementById('veil').style.display='none';
  document.getElementById('start').disabled=true;
  document.getElementById('status').textContent='Recording. Steer with the arrow keys.';
  document.getElementById('hr').textContent=cfg.cond.toUpperCase()+' · MAP '+cfg.map;
  t0=performance.now(); lastF=0; lastS=t0;
  raf=requestAnimationFrame(loop);
}
function stop(){
  playing=false; cancelAnimationFrame(raf); keys={left:false,right:false}; caps();
  document.getElementById('start').disabled=false;
  document.getElementById('veil').style.display='';
  document.getElementById('veil').firstElementChild.innerHTML=
    'Round over<small>'+found+' collected in '+cfg.dur+' seconds</small>';
  save();
}

/* ---- keys ------------------------------------------------------------- */
function caps(){
  document.getElementById('kl').className='cap'+(keys.left?' on':'');
  document.getElementById('kr').className='cap'+(keys.right?' on':'');
}
addEventListener('keydown',function(e){
  var k=e.key.toLowerCase();
  if(k==='arrowleft'||k==='a'){keys.left=true;e.preventDefault()}
  else if(k==='arrowright'||k==='d'){keys.right=true;e.preventDefault()}
  else if(k===' '&&!playing){start();e.preventDefault()}
  caps();
});
addEventListener('keyup',function(e){
  var k=e.key.toLowerCase();
  if(k==='arrowleft'||k==='a')keys.left=false;
  else if(k==='arrowright'||k==='d')keys.right=false;
  caps();
});
document.getElementById('start').onclick=start;

/* ---- saving ----------------------------------------------------------- */
function save(){
  var id='run_'+Date.now();
  var row={id:id, cond:cfg.cond, map:cfg.map, dur:cfg.dur, found:found,
           at:new Date().toISOString(),
           cols:'x,y,heading,t,key(0 none 1 left 2 right)',
           samples:samples, marks:marks,
           physics:{base:BASE,ratio:RATIO,rot:ROT,detect:DETECT,hit:HIT,
                    cell:CELL,canvas:CANVAS,sample:SAMPLE}};
  if(DB){
    DB.collection('runs').doc(id).set(row).then(function(){
      document.getElementById('status').innerHTML='<span class="ok">Saved.</span> '+
        found+' collected. Claude can read this round now.';
      list();
    }).catch(function(e){
      document.getElementById('status').textContent='Could not save ('+(e&&e.code||'error')+
        '). Use the download button instead.';
      offer(row);
    });
  } else { offer(row); }
}
function offer(row){
  var host=document.getElementById('dl'); host.innerHTML='';
  if(!DL){ host.textContent='Saving is unavailable in this view.'; return; }
  var b=document.createElement('button'); b.className='sm';
  b.textContent='Download the last round as JSON';
  b.onclick=function(){ DL.save({filename:row.id+'.json',
    data:new Blob([JSON.stringify(row)],{type:'application/json'})}); };
  host.appendChild(b);
}
function list(){
  if(!DB) return;
  DB.collection('runs').get().then(function(docs){
    var host=document.getElementById('runs');
    var rows=(docs||[]).map(function(d){return d.data?d.data():d});
    if(!rows.length){ host.innerHTML='<p class="note">Nothing recorded yet.</p>'; return; }
    rows.sort(function(a,b){return (b.at||'').localeCompare(a.at||'')});
    var h='<table><tr><th>When</th><th>Condition</th><th>Map</th><th>Round</th>'+
          '<th>Found</th><th>Samples</th><th></th></tr>';
    rows.forEach(function(r){
      h+='<tr><td>'+new Date(r.at).toLocaleString()+'</td><td>'+r.cond+'</td><td>'+r.map+
         '</td><td>'+r.dur+' s</td><td><b>'+r.found+'</b></td><td>'+
         ((r.samples||[]).length)+'</td>'+
         '<td><button class="sm" data-id="'+r.id+'">Delete</button></td></tr>';
    });
    host.innerHTML=h+'</table>';
    [].forEach.call(host.querySelectorAll('button[data-id]'),function(b){
      b.onclick=function(){ DB.collection('runs').doc(b.dataset.id).delete().then(list); };
    });
  }).catch(function(){});
}

reset();
(async function(){
  try{ DB=await window.claude.use('db'); }catch(e){}
  try{ DL=await window.claude.use('downloads'); }catch(e){}
  if(DB) list();
  else document.getElementById('dl').textContent='Not signed in, so rounds cannot be saved here.';
})();
</script></body></html>"""

out = here/"mocks/pub/sfgplay.html"
out.write_text(HTML.replace("__MAPS__", json.dumps(MAPS, separators=(",", ":"))))
print(out, out.stat().st_size//1024, "KB")
