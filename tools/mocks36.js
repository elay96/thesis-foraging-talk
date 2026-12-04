/* ============================================================
   Mocks for slide 3 (explore and exploit) and slide 6
   (what just happened / from spatial search to memory search).
   Nothing here is wired into the deck. Everything uses the deck's
   own helpers and tokens, so a chosen option drops straight in.
   ============================================================ */

/* ---------- slide 3 · option A · two photographs ---------- */
/* four palms, and the forager stops at none of them: one flowing line, no cusps */
const _ex=[[-180,500],[40,430],[178,300],[306,366],[428,528],[548,476],
           [656,334],[742,436],[818,648],[950,706],[1070,690]];
const EXP_D=smooth(_ex);

const _xk=knotFood([441,544],154,112,6.9,rng(31),11);
let _xp=[[-180,544]];
_xp=_xp.concat(run([-180,544],[441,544],9,70));
_xp=_xp.concat(_xk.pts);
const XPL_D=smooth(_xp), XPL_FOOD=_xk.food;

/* the same two scenes at tile size, for option B */
const MEXP_D=smooth([[-60,180],[20,156],[92,112],[164,150],[232,220],[298,196],
                     [362,128],[418,172],[472,250],[548,272],[610,262]]);
const _mk=knotFood([268,168],64,74,5.6,rng(17),7);
let _mx=[[-60,168]];
_mx=_mx.concat(run([-60,168],[268,168],7,22));
_mx=_mx.concat(_mk.pts);
const MXPL_D=smooth(_mx), MXPL_FOOD=_mk.food;
function tile(x,y,w,h,shot,lab,layer){
  return '<div class="mtile" style="left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+
    'px;background-image:url('+shot+')">'+layer+'<b>'+lab+'</b></div>';
}

/* ---------- a static explore / exploit strip ---------- */
function strip(x,y,w,h,segs){
  return '<div class="mstrip" style="left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px">'+
    segs.map(function(q){
      return '<div class="seg '+q[0]+'" style="width:'+(q[1]*100).toFixed(2)+'%">'+
        (q[1]>0.07?(q[0]==='x'?'Exploit':'Explore'):'')+'</div>';
    }).join('')+'</div>';
}

/* ---------- slide 6 · Kinneret figure 2, redrawn ---------- */
const FANW=[['Horse','f'],['Cow','f'],['Sheep','f'],['Pig','f'],
  ['Cat','p'],['Dog','p'],['Rabbit','p'],['Mouse','p'],
  ['Fish','s'],['Dolphin','s'],['Shark','s'],['Whale','s'],
  ['Elephant','w'],['Lion','w'],['Tiger','w'],['Monkey','w']];
const FANC={f:'#7B5BD6',p:'#12916B',s:'#C07510',w:'#2E96CF'};
function fanSVG(w,h){
  const ox=16, oy=h/2, AM=50*Math.PI/180, R=Math.min(w-236, h*0.452);
  const n=FANW.length;
  let s='<svg viewBox="0 0 '+w+' '+h+'" style="width:'+w+'px;height:'+h+'px">';
  let txt='';
  FANW.forEach(function(q,i){
    const a=-AM+(i/(n-1))*2*AM, c=FANC[q[1]];
    const tx=ox+Math.cos(a)*R, ty=oy+Math.sin(a)*R;
    s+='<line x1="'+ox+'" y1="'+oy.toFixed(1)+'" x2="'+tx.toFixed(1)+'" y2="'+ty.toFixed(1)+
       '" stroke="'+c+'" stroke-width="2.6" stroke-linecap="round"/>';
    txt+='<text x="'+(tx+13).toFixed(1)+'" y="'+(ty+10).toFixed(1)+'" font-size="30" '+
         'font-weight="500" fill="'+c+'" font-family="var(--f)" '+
         'transform="rotate('+(a*180/Math.PI).toFixed(2)+' '+(tx+13).toFixed(1)+' '+
         ty.toFixed(1)+')">'+q[0]+'</text>';
  });
  return s+txt+'<circle cx="'+ox+'" cy="'+oy.toFixed(1)+'" r="7" fill="#111315"/></svg>';
}

/* ---------- slide 6 · Kinneret figure 3, redrawn ---------- */
const JN={Cow:[338,46],Horse:[74,152],Pig:[304,252],Duck:[250,392],
          Lion:[444,566],Zebra:[322,712],Cheetah:[100,650]};
const JE=[['Cow','Horse',0],['Horse','Pig',0],['Pig','Duck',0],
          ['Duck','Lion',1],['Lion','Zebra',0],['Zebra','Cheetah',0]];
function jumpsSVG(w,h){
  function edge(k){ const p=JN[k]; return {x:p[0],y:p[1],rx:k.length*9.4+16,ry:27}; }
  let s='<svg viewBox="0 0 540 760" style="width:'+w+'px;height:'+h+'px">';
  JE.forEach(function(q){
    const a=edge(q[0]), b=edge(q[1]);
    let ux=b.x-a.x, uy=b.y-a.y; const L=Math.hypot(ux,uy); ux/=L; uy/=L;
    const ta=1/Math.hypot(ux/a.rx,uy/a.ry), tb=1/Math.hypot(ux/b.rx,uy/b.ry);
    const x1=a.x+ux*(ta+8), y1=a.y+uy*(ta+8);
    const x2=b.x-ux*(tb+20), y2=b.y-uy*(tb+20);
    const col=q[2]?'#7B5BD6':'#1C1E1F', wd=q[2]?7:5.4;
    s+='<line x1="'+x1.toFixed(1)+'" y1="'+y1.toFixed(1)+'" x2="'+x2.toFixed(1)+'" y2="'+
       y2.toFixed(1)+'" stroke="'+col+'" stroke-width="'+wd+'" stroke-linecap="round"'+
       (q[2]?' stroke-dasharray="20 17"':'')+'/>';
    const nx=-uy, ny=ux, hx=x2+ux*19, hy=y2+uy*19;
    s+='<path d="M '+hx.toFixed(1)+' '+hy.toFixed(1)+' L '+(x2+nx*11).toFixed(1)+' '+
       (y2+ny*11).toFixed(1)+' L '+(x2-nx*11).toFixed(1)+' '+(y2-ny*11).toFixed(1)+
       ' Z" fill="'+col+'"/>';
  });
  Object.keys(JN).forEach(function(k){
    const p=JN[k];
    s+='<text x="'+p[0]+'" y="'+(p[1]+12)+'" text-anchor="middle" font-size="35" '+
       'font-weight="500" fill="#111315" font-family="var(--f)">'+k+'</text>';
  });
  return s+'</svg>';
}

/* ---------- slide 6 · the memory walk as one track ---------- */
const TRK=[['horse','f'],['cow','f'],['pig','f'],
           ['shark','s'],['whale','s'],['dolphin','s'],
           ['lion','w'],['zebra','w']];
const TINT={f:'#EDE6FD',s:'#FBEBD3',w:'#DCEEFA'};
const TINK={f:'#7B5BD6',s:'#C07510',w:'#2E96CF'};
function trackSVG(W){
  const FS=32, PAD=23, GIN=17, GOUT=108, CY=272, CH=88, BT=404, BH=96;
  const wd=TRK.map(function(q){ return q[0].length*17.4+PAD*2; });
  let total=0;
  TRK.forEach(function(q,i){
    total+=wd[i];
    if(i<TRK.length-1) total+=(TRK[i+1][1]===q[1]?GIN:GOUT);
  });
  let x=(W-total)/2;
  const box=[];
  TRK.forEach(function(q,i){
    box.push({x:x,w:wd[i],c:q[1],t:q[0]});
    x+=wd[i]+(i<TRK.length-1?(TRK[i+1][1]===q[1]?GIN:GOUT):0);
  });
  let s='<svg viewBox="0 0 '+W+' 510" style="width:'+W+'px;height:510px">';
  /* the hops, drawn above the words */
  for(let i=0;i<box.length-1;i++){
    const a=box[i], b=box[i+1];
    const x1=a.x+a.w/2, x2=b.x+b.w/2, same=(a.c===b.c);
    const rise=same?68:182, mx=(x1+x2)/2;
    const col=same?'#2FBFA8':'#1C1E1F';
    s+='<path d="M '+x1.toFixed(1)+' '+(CY-6)+' Q '+mx.toFixed(1)+' '+(CY-6-rise)+' '+
       x2.toFixed(1)+' '+(CY-6)+'" fill="none" stroke="'+col+'" stroke-width="'+
       (same?5:7)+'" stroke-linecap="round"'+(same?'':' stroke-dasharray="21 18"')+'/>';
    const ax=x2-(x2-mx)*0.10, ay=CY-6-rise*0.16;
    const ux=(x2-ax), uy=(CY-6-ay), L=Math.hypot(ux,uy)||1;
    const nx=-uy/L, ny=ux/L;
    s+='<path d="M '+x2.toFixed(1)+' '+(CY-8)+' L '+(x2-ux/L*20+nx*10).toFixed(1)+' '+
       (CY-8-uy/L*20+ny*10).toFixed(1)+' L '+(x2-ux/L*20-nx*10).toFixed(1)+' '+
       (CY-8-uy/L*20-ny*10).toFixed(1)+' Z" fill="'+col+'"/>';
  }
  /* the words */
  box.forEach(function(b){
    s+='<rect x="'+b.x.toFixed(1)+'" y="'+CY+'" width="'+b.w.toFixed(1)+'" height="'+CH+
       '" rx="24" fill="'+TINT[b.c]+'"/>'+
       '<text x="'+(b.x+b.w/2).toFixed(1)+'" y="'+(CY+CH/2+12)+'" text-anchor="middle" '+
       'font-size="'+FS+'" font-weight="500" fill="#111315" font-family="var(--f)">'+
       b.t+'</text>';
  });
  /* the same two phases, read straight off the words above */
  const x0=box[0].x, x1=box[box.length-1].x+box[box.length-1].w;
  const runs=[]; let st=0;
  for(let i=1;i<=box.length;i++){
    if(i===box.length || box[i].c!==box[st].c){
      runs.push([box[st].x, box[i-1].x+box[i-1].w]); st=i;
    }
  }
  s+='<clipPath id="bclip"><rect x="'+x0.toFixed(1)+'" y="'+BT+'" width="'+(x1-x0).toFixed(1)+
     '" height="'+BH+'" rx="20"/></clipPath><g clip-path="url(#bclip)">'+
     '<rect x="'+x0.toFixed(1)+'" y="'+BT+'" width="'+(x1-x0).toFixed(1)+'" height="'+BH+
     '" fill="#FFFFFF" stroke="#D7DEE4" stroke-width="2"/>';
  runs.forEach(function(r){
    s+='<rect x="'+r[0].toFixed(1)+'" y="'+BT+'" width="'+(r[1]-r[0]).toFixed(1)+
       '" height="'+BH+'" fill="#2FBFA8"/>'+
       '<text x="'+((r[0]+r[1])/2).toFixed(1)+'" y="'+(BT+BH/2+10)+'" text-anchor="middle" '+
       'font-size="25" font-weight="600" fill="#07201C" font-family="var(--f)">Exploit</text>';
  });
  for(let i=0;i<runs.length-1;i++){
    s+='<text x="'+((runs[i][1]+runs[i+1][0])/2).toFixed(1)+'" y="'+(BT+BH/2+10)+
       '" text-anchor="middle" font-size="23" font-weight="600" fill="#58626A" '+
       'font-family="var(--f)">Explore</text>';
  }
  return s+'</g></svg>';
}

/* ============================================================
   the mocks themselves
   ============================================================ */
const MOCKS=[

/* ---------------- slide 3 ---------------- */
{sec:'Slide 3 &middot; explore and exploit',
 secsub:'Three ways to say the same thing. Today it is two text cells and a third '+
   'cell of prose; every version below cuts the prose and lets a picture carry it.'},

{lab:'NOW', title:'What is on the slide today',
 why:'Two words, two paragraphs, and a third cell that names the switching rate. '+
   'It reads, but nothing on it is a picture, and it is the third text slide in a row.',
 html:DECK[2].html},

{lab:'A', title:'Two photographs, two states',
 why:'Your own suggestion, taken literally: on the left the forager crosses four palms '+
   'and stops at none, on the right it works one palm until the bananas are gone. '+
   'Same grove, same monkey, same animation engine as slides 2 and 4, so it is already '+
   'built. One line of text each, no paragraph.',
 html:
  photoCell({x:M,y:M,w:883,h:952,shot:CANOPY_W,size:'nar',
    hl:'Explore',
    say:'Leave what you have, and go and look.',
    layer:groveLayer({x:0,y:0,w:883,h:952,d:EXP_D,food:[],mk:128,dur:22})})+
  photoCell({x:M+883+G,y:M,w:883,h:952,shot:CANOPY_C,size:'nar',
    hl:'Exploit',
    say:'Work the patch you are standing in.',
    layer:groveLayer({x:0,y:0,w:883,h:952,d:XPL_D,food:XPL_FOOD,bs:116,mk:128,dur:22})})},

{lab:'B', title:'One line, two modes',
 why:'The line you asked about. One session, read left to right: white is explore, '+
   'teal is exploit, and the two photographs hang off the segments they belong to. '+
   'It is the same bar that runs under slide 4, so this slide teaches the reader how '+
   'to read slide 4 before slide 4 arrives, and the switching rate becomes obvious '+
   'rather than asserted.',
 html:
  cell({x:M,y:M,w:1792,h:952,
    hl:'One walk, two modes, over and over',
    body:
      tile(52,200,480,320,CANOPY_W,'Explore',
        groveLayer({x:0,y:0,w:480,h:320,d:MEXP_D,food:[],mk:62,dur:19}))+
      tile(1247,200,480,320,CANOPY_C,'Exploit',
        groveLayer({x:0,y:0,w:480,h:320,d:MXPL_D,food:MXPL_FOOD,bs:52,mk:62,dur:19}))+
      '<div class="mcard" style="left:612px;top:200px;width:560px;height:320px">'+
        '<div style="font-size:84px;font-weight:700;letter-spacing:-.04em;line-height:1">'+
        'One</div><div style="font-size:32px;color:var(--say);margin-top:18px;'+
        'line-height:1.34">number follows the whole talk: how often the forager '+
        '<span style="background:var(--c5);border-radius:8px;padding:2px 10px">flips</span> between the two.</div></div>'+
      '<svg style="position:absolute;left:52px;top:520px;width:1688px;height:118px" '+
        'viewBox="0 0 1688 118">'+
        '<path d="M 240 0 C 240 62 118 56 118 118" fill="none" stroke="#B6BEC6" '+
          'stroke-width="3"/>'+
        '<path d="M 1435 0 L 1435 118" fill="none" stroke="#B6BEC6" stroke-width="3"/></svg>'+
      strip(52,638,1688,104,[['e',0.14],['x',0.16],['e',0.07],['x',0.25],
                            ['e',0.08],['x',0.30]])+
      '<div style="position:absolute;left:52px;top:782px;font-size:30px;color:var(--mut)">'+
        'one twelve-minute session, start to finish</div>'})},

{lab:'C', title:'The choice, as a loop',
 why:'No photograph at all: the slide states that foraging is a decision taken again '+
   'and again, and names the one number the talk follows. The cheapest of the three to '+
   'read from the back of the room, and the easiest to talk over, but it asserts rather '+
   'than shows.',
 html:
  cell({x:M,y:M,w:1792,h:952,
    hl:'Foraging is one choice, taken again and again',
    body:'<div style="position:absolute;left:52px;top:236px;width:1688px">'+
      '<svg viewBox="0 0 1688 610" style="width:1688px;height:610px">'+
        '<rect x="96" y="150" width="540" height="310" rx="48" fill="var(--c3)"/>'+
        '<rect x="1052" y="150" width="540" height="310" rx="48" fill="var(--c2)"/>'+
        '<text x="366" y="282" text-anchor="middle" font-size="72" font-weight="600" '+
          'fill="#0D2825" font-family="var(--f)">Explore</text>'+
        '<text x="366" y="346" text-anchor="middle" font-size="33" '+
          'fill="#17413C" font-family="var(--f)">leave, and go and look</text>'+
        '<text x="1322" y="282" text-anchor="middle" font-size="72" font-weight="600" '+
          'fill="#3A2A0C" font-family="var(--f)">Exploit</text>'+
        '<text x="1322" y="346" text-anchor="middle" font-size="33" '+
          'fill="#5A4312" font-family="var(--f)">work what you are standing in</text>'+
        '<path d="M 300 150 C 340 40 1348 40 1388 150" fill="none" stroke="#1C1E1F" '+
          'stroke-width="7" stroke-linecap="round"/>'+
        '<path d="M 1388 150 L 1366 104 L 1410 104 Z" fill="#1C1E1F"/>'+
        '<path d="M 1388 460 C 1348 570 340 570 300 460" fill="none" stroke="#1C1E1F" '+
          'stroke-width="7" stroke-linecap="round"/>'+
        '<path d="M 300 460 L 278 506 L 322 506 Z" fill="#1C1E1F"/>'+
        '<rect x="694" y="252" width="300" height="106" rx="30" fill="var(--c5)"/>'+
        '<text x="844" y="316" text-anchor="middle" font-size="40" font-weight="600" '+
          'fill="#13171A" font-family="var(--f)">switching rate</text>'+
      '</svg></div>'+
      '<div style="position:absolute;left:52px;bottom:52px;font-size:33px;'+
        'color:var(--mut)">how often it flips is the one number this talk follows</div>'})},

/* ---------------- slide 6 ---------------- */
{sec:'Slide 6 &middot; from spatial search to memory search',
 secsub:'New headline on both. No body prose on either. Kinneret’s second and third '+
   'figures are redrawn as vector so they sit at slide size without a JPEG edge, and '+
   'the thinking head moves to the bottom right.'},

{lab:'NOW', title:'What is on the slide today',
 why:'Three cells, three bitmaps lifted from the PowerPoint, and a line of prose under '+
   'two of them. The bitmaps are soft at this size and the three-column split makes the '+
   'reader work left to right before the point lands.',
 html:DECK[5].html},

{lab:'D', title:'Both figures, redrawn',
 why:'The two figures you wanted rebuilt, now as vector: the category fan on the left, '+
   'the route you actually took on the right, the long jump dashed and purple so it '+
   'separates itself from the short hops. The thinking head sits bottom right at a size '+
   'that reads as an aside, not as evidence. No body text at all.',
 html:
  cell({x:M,y:M,w:1792,h:952,
    hl:'From spatial search to memory search',
    body:
      '<div style="position:absolute;left:52px;top:170px">'+fanSVG(600,724)+'</div>'+
      '<div style="position:absolute;left:700px;top:172px">'+jumpsSVG(560,758)+'</div>'+
      '<img class="kbook" src="'+K_BOOKS+'" alt="searching memory" '+
        'style="right:52px;bottom:58px;width:430px">'})},

{lab:'E', title:'One element: the walk through memory',
 why:'The simple bento element. The words come out in the order you produced them; the '+
   'short hops inside a category are solid, the jump between categories is dashed; and '+
   'the bar underneath is the same explore and exploit bar from slide 4, read straight '+
   'off the words above it. That is the whole argument of the slide in one picture, and '+
   'it rhymes with the grove rather than restating it in words.',
 html:
  cell({x:M,y:M,w:1792,h:952,
    hl:'From spatial search to memory search',
    body:'<div style="position:absolute;left:52px;top:215px">'+trackSVG(1328)+'</div>'+
      '<img class="kbook" src="'+K_BOOKS+'" alt="searching memory" '+
        'style="right:52px;bottom:58px;width:350px">'})}
];
