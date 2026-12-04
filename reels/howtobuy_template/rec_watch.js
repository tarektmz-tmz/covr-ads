// "5 steps to buy your first steel Daytona": frame-by-frame phone recording (silent draft timing).
const {chromium}=require('playwright');
const fs=require('fs');
const OUT=process.argv[2]; fs.mkdirSync(OUT+'/f',{recursive:true});
const FPS=30, VH=802, HDR=70, SITE='https://advancewatchco.ae';
let frame=0; const taps=[]; const log=[]; const T=()=>frame/FPS;
(async()=>{
const b=await chromium.launch();
const c=await b.newContext({viewport:{width:390,height:VH},deviceScaleFactor:2,isMobile:true,hasTouch:true});
await c.route(/shop\.app|ip-api|shopifysvc|googletagmanager|google-analytics|doubleclick|facebook\.net/,r=>r.abort());
const p=await c.newPage(); const cdp=await c.newCDPSession(p);
const CSS=`popup-modal{display:none!important} a[href^="tel:"]{visibility:hidden!important} button[data-toggle-filters]{display:none!important} html,*{scroll-behavior:auto!important}`;
const prep=async()=>{await p.addStyleTag({content:CSS}).catch(()=>{});await p.evaluate(()=>document.querySelectorAll('popup-modal').forEach(e=>e.remove())).catch(()=>{});};
async function nav(url){
  for(let i=0;i<4;i++){try{await p.goto(SITE+url,{waitUntil:'domcontentloaded',timeout:60000});break}catch(e){console.log('nav retry',url);await p.waitForTimeout(3000)}}
  await p.waitForTimeout(2500); await prep();
  await p.evaluate(async()=>{const H=document.body.scrollHeight;for(let y=0;y<H;y+=500){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,90))}window.scrollTo(0,0)});
  await p.waitForTimeout(1200); await prep();
  await cdp.send('Animation.enable').catch(()=>{}); await cdp.send('Animation.setPlaybackRate',{playbackRate:0.3}).catch(()=>{});
  await p.evaluate(()=>document.querySelectorAll('video').forEach(v=>{v.playbackRate=0.35})).catch(()=>{});
  log.push(`${T().toFixed(2)} nav ${url}`);
}
const shot=async()=>{await p.screenshot({path:`${OUT}/f/${String(frame).padStart(5,'0')}.jpg`,type:'jpeg',quality:88});frame++;};
const hold=async tEnd=>{while(T()<tEnd) await shot();};
const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
async function scrollTo(y,tEnd){
  const y0=await p.evaluate(()=>scrollY); const max=await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight);
  y=Math.max(0,Math.min(max,y)); const t0=T(), d=tEnd-t0;
  while(T()<tEnd){const k=d>0?ease(Math.min(1,(T()-t0)/d)):1; await p.evaluate(v=>window.scrollTo(0,v),Math.round(y0+(y-y0)*k)); await shot();}
  await p.evaluate(v=>window.scrollTo(0,v),Math.round(y));
}
const yOf=(re,sel='h1,h2,h3,p,span,a,button,label,div,td,th,dt,dd')=>p.evaluate(([src,sel])=>{const r=new RegExp(src,'i');
  const el=[...document.querySelectorAll(sel)].find(e=>{const b=e.getBoundingClientRect();return b.height>0&&r.test((e.innerText||'').trim())&&![...e.children].some(ch=>r.test((ch.innerText||'').trim()))});
  return el?el.getBoundingClientRect().top+scrollY:null;},[re,sel]);
const visRect=(sel,re)=>p.evaluate(([sel,src])=>{const r=src?new RegExp(src,'i'):null;
  const el=[...document.querySelectorAll(sel)].find(e=>{const b=e.getBoundingClientRect();return b.width>0&&b.height>0&&b.top>=0&&b.bottom<=innerHeight&&b.left>=0&&b.right<=innerWidth&&(!r||r.test((e.innerText||'').trim()))});
  if(!el) return null; const b=el.getBoundingClientRect(); return {x:b.left+b.width/2,y:b.top+b.height/2,href:el.getAttribute('href')};},[sel,re]);
function tap(r,label){ if(!r){console.log('MISSING',label);return} taps.push({t:+T().toFixed(3),x:r.x,y:r.y}); log.push(`${T().toFixed(2)} tap ${label} ${Math.round(r.x)},${Math.round(r.y)}`); }

// ---------- Step 1: search bar
const QUERY='Advance Watch Co';
const KEYS=['qwertyuiop','asdfghjkl','zxcvbnm'];
await p.setContent(`<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>
 body{margin:0;font-family:-apple-system,'Inter',Helvetica,Arial,sans-serif;background:#fff;height:802px;overflow:hidden;color:#111}
 .bar{margin:10px 12px;height:46px;border-radius:14px;background:#EEEEF1;display:flex;align-items:center;padding:0 14px;font-size:18px}
 .bar svg{width:18px;height:18px;margin-right:10px;flex:none}
 #q{white-space:pre} .caret{display:inline-block;width:2px;height:22px;background:#0A84FF;margin-left:1px;vertical-align:middle}
 #sug{display:none;padding:6px 16px}
 .lab{font-size:13px;color:#8a8a8e;font-weight:600;letter-spacing:.02em;margin:14px 0 8px;text-transform:uppercase}
 .hit{display:flex;align-items:center;gap:14px;padding:10px 12px;border-radius:14px;background:#F4F4F6}
 .hit img{width:44px;height:44px;border-radius:10px;background:#000;padding:6px;box-sizing:border-box}
 .hit b{font-size:17px;display:block} .hit span{font-size:14px;color:#8a8a8e}
 .row{display:flex;align-items:center;gap:12px;padding:12px 4px;font-size:17px;border-bottom:1px solid #eee}
 .row svg{width:16px;height:16px;color:#8a8a8e}
 .kb{position:absolute;left:0;right:0;bottom:0;background:#D2D5DB;padding:8px 3px 30px}
 .kr{display:flex;justify-content:center;gap:6px;margin:0 0 11px}
 .k{width:33px;height:42px;background:#fff;border-radius:5px;box-shadow:0 1px 0 #898a8d;display:flex;align-items:center;justify-content:center;font-size:22px}
 .k.w{width:180px;font-size:16px} .k.g{background:#ABB0BA;width:84px;font-size:16px} .k.on{background:#ABB0BA}
</style></head><body>
<div class="bar"><svg viewBox="0 0 20 20"><circle cx="8.5" cy="8.5" r="6.5" fill="none" stroke="#8a8a8e" stroke-width="2.2"/><path d="M13.5 13.5L18 18" stroke="#8a8a8e" stroke-width="2.2" stroke-linecap="round"/></svg><span id="q"></span><span class="caret" id="ca"></span></div>
<div id="sug"><div class="lab">Top hit</div>
 <div class="hit" id="hit"><img src="https://advancewatchco.ae/cdn/shop/files/Favicon_2.svg?height=96&width=96"><div><b>Advance Watch Co.</b><span>advancewatchco.ae</span></div></div>
 <div class="lab">Search suggestions</div>
 <div class="row"><svg viewBox="0 0 20 20"><circle cx="8.5" cy="8.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M13.5 13.5L18 18" stroke="currentColor" stroke-width="2.2"/></svg><span id="s1"></span></div>
</div>
<div class="kb">${KEYS.map(r=>`<div class="kr">${[...r].map(k=>`<div class="k" data-k="${k}">${k}</div>`).join('')}</div>`).join('')}
 <div class="kr"><div class="k g">123</div><div class="k w" data-k=" ">space</div><div class="k g" style="background:#0A84FF;color:#fff">go</div></div></div>
</body></html>`);
await p.waitForTimeout(1500);
const t0=0.7, per=0.11;
while(T()<3.0){
  const t=T(); const n=Math.max(0,Math.min(QUERY.length,Math.floor((t-t0)/per)+1));
  const typed=t<t0?'':QUERY.slice(0,n); const last=typed.slice(-1).toLowerCase();
  const pressing=t>=t0&&t<t0+QUERY.length*per&&((t-t0)%per)<per*0.6;
  await p.evaluate(([typed,last,pressing,blink])=>{
    document.getElementById('q').textContent=typed;
    document.getElementById('ca').style.opacity=blink?1:0;
    document.getElementById('sug').style.display=typed.length>=3?'block':'none';
    document.getElementById('s1').textContent=typed.toLowerCase();
    document.querySelectorAll('.k').forEach(k=>k.classList.toggle('on',pressing&&k.dataset.k===last));
  },[typed,last,pressing,(Math.floor(t*2)%2===0)||(t>=t0&&t<t0+QUERY.length*per)]);
  if(Math.abs(t-2.75)<0.017){const r=await p.evaluate(()=>{const b=document.getElementById('hit').getBoundingClientRect();return {x:b.left+b.width/2,y:b.top+b.height/2}});tap(r,'top hit');}
  await shot();
}
// ---------- Step 2: homepage -> Rolex -> Daytona
await nav('/');
await hold(6.25);
tap(await visRect('a[href="/collections/rolex-watches"]'),'Rolex logo'); await hold(6.5);
await nav('/collections/rolex-watches'); await hold(6.9);
{ const ly=await p.evaluate(()=>{const a=[...document.querySelectorAll('main a[href="/collections/rolex-day-date"]')].find(e=>e.getBoundingClientRect().height>0);return a?a.getBoundingClientRect().top+scrollY:null});
  log.push('day-date link y '+ly); if(ly>500) await scrollTo(ly-330,8.1); }
await hold(8.65);
tap(await visRect('main a[href="/collections/rolex-day-date"]'),'Day-Date'); await hold(8.9);
// ---------- Step 3: Oystersteel filter
await nav('/collections/rolex-day-date');
await hold(9.3);
const fy=await yOf('^Filter by material$');
await scrollTo(fy-HDR-10,10.4); await hold(11.5);
const os=await visRect('label','^Everose gold$'); tap(os,'Everose gold');
await hold(11.7);
await nav('/collections/rolex-day-date?filter.p.m.custom.case_material=18+ct+Everose+gold&sort_by=price-descending');
{ const fy2=await yOf('^Filter by material$'); await p.evaluate(v=>window.scrollTo(0,v),Math.round(fy2-HDR-10)); }
await hold(11.9);
const py=await p.evaluate(()=>{const a=[...document.querySelectorAll('main a[href*="228235-everose-gold-slate-ombre"]')].find(e=>e.getBoundingClientRect().height>0);return a?a.getBoundingClientRect().top+scrollY:null}); log.push('target y '+py);
await scrollTo(py-HDR-75,12.9); await hold(15.5);
// ---------- Step 4: product page: price, condition, comes with
const prod=await visRect('main a[href*="228235-everose-gold-slate-ombre"]'); tap(prod,'Day-Date 228235'); await hold(15.8);
await nav(prod.href.replace(SITE,''));
await hold(15.95);
const pr=await yOf('^PRICE$');
await scrollTo(pr-260,16.55); await hold(16.95);
const ea=await yOf('^Everything about this watch$');
const cw=await yOf('^Comes with$','td,th,dt,dd,div,span,p');
log.push('ea '+ea+' comes '+cw);
await scrollTo(ea-HDR-30,17.4);
await scrollTo(Math.max(ea-HDR-30,cw-560),18.35); await hold(18.85);
const rs=await yOf('^RESERVE ON WHATSAPP$','a');
await scrollTo(pr-260,19.85); await hold(21.45);
tap(await visRect('a','^RESERVE ON WHATSAPP$'),'Reserve');
// ---------- Step 5b: WhatsApp-style chat (appended after the Reserve tap)
await hold(21.7);
const C0=T();
const MSGS=[ // who: me (customer) / awc ; at: time bubble appears (relative); type: seconds the customer types before sending
 {who:'me', at:0.8, pre:true, text:'Hi, I\'m interested in the Rolex Day-Date 40 228235 – Everose Gold, Slate Ombré Dial, President (Ref 228235). Is it available?<br><span class="lnk">advancewatchco.ae/products/rolex-day-date-40-228235-everose-gold-slate-ombre-dial-president</span>'},
 {who:'awc', at:2.4, typing:1.1, text:'Thank you for reaching out 🙌<br>When are you ready to buy this watch? We will meet you, deliver the watch and give you a personal handover experience.'},
];
const CHAT_END=4.3;
await p.setContent(`<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>
 body{margin:0;font-family:-apple-system,'Inter',Helvetica,Arial,'Noto Color Emoji',sans-serif;height:802px;overflow:hidden;background:#EFE7DE;color:#111}
 .hd{position:absolute;top:0;left:0;right:0;height:60px;background:#F6F6F6;border-bottom:1px solid #ddd;display:flex;align-items:center;padding:0 10px;gap:10px;z-index:2}
 .hd .bk{font-size:30px;color:#0A84FF;width:18px;line-height:1}
 .hd img{width:38px;height:38px;border-radius:50%;background:#000;padding:5px;box-sizing:border-box}
 .hd b{font-size:16px;display:block} .hd span{font-size:12.5px;color:#777}
 #list{position:absolute;top:61px;left:0;right:0;bottom:62px;overflow:hidden;padding:0 10px}
 #inner{position:absolute;left:10px;right:10px;bottom:8px}
 .day{margin:10px auto 8px;background:#fff;border-radius:8px;font-size:12px;color:#555;padding:4px 10px;width:max-content}
 .b{max-width:78%;padding:7px 10px 6px;border-radius:12px;font-size:17px;line-height:1.32;margin:5px 0;box-shadow:0 1px 0 rgba(0,0,0,.08);position:relative;word-wrap:break-word}
 .me{background:#D9FDD3;margin-left:auto;border-top-right-radius:4px}
 .awc{background:#fff;margin-right:auto;border-top-left-radius:4px}
 .tm{display:block;text-align:right;font-size:11px;color:#777;margin-top:2px}
 .tk{color:#34B7F1;margin-left:3px;letter-spacing:-3px}
 .lnk{color:#027EB5;font-size:14px;word-break:break-all}
 .ty{display:none;width:max-content} .ty i{display:inline-block;width:8px;height:8px;border-radius:50%;background:#999;margin:0 2px}
 .ft{position:absolute;bottom:0;left:0;right:0;min-height:62px;background:#F6F6F6;border-top:1px solid #ddd;display:flex;align-items:flex-end;padding:9px 8px 12px;gap:8px;box-sizing:border-box}
 .ft .plus{font-size:28px;color:#0A84FF;line-height:36px;width:24px;text-align:center}
 #inp{flex:1;min-height:36px;background:#fff;border:1px solid #ddd;border-radius:18px;padding:7px 12px;font-size:17px;line-height:1.3;box-sizing:border-box;max-height:150px;overflow:hidden}
 #inp .ph{color:#aaa}
 #send{width:36px;height:36px;border-radius:50%;background:#25D366;display:flex;align-items:center;justify-content:center;flex:none}
</style></head><body>
<div class="hd"><span class="bk">‹</span><img src="https://advancewatchco.ae/cdn/shop/files/Favicon_2.svg?height=96&width=96"><div><b>Advance Watch Co.</b><span id="st">online</span></div></div>
<div id="list"><div id="inner"><div class="day">Today</div>
${MSGS.map((m,i)=>`<div class="b ${m.who}" id="m${i}" style="display:none">${m.text}<span class="tm">${['9:39','9:40','9:40','9:41','9:41','9:41'][i]}${m.who==='me'?'<span class="tk">✓✓</span>':''}</span></div>`).join('')}
<div class="b awc ty" id="ty"><i></i><i></i><i></i></div></div></div>
<div class="ft"><span class="plus">+</span><div id="inp"><span class="ph">Message</span></div><div id="send"><svg width="18" height="18" viewBox="0 0 24 24"><path d="M3 20l18-8L3 4v6l12 2-12 2z" fill="#fff"/></svg></div></div>
</body></html>`);
await p.waitForTimeout(1200);
while(T()<C0+CHAT_END){
  const t=T()-C0;
  const state=MSGS.map((m,i)=>{
    let inp=null;
    if(m.who==='me'){
      if(m.pre && t<m.at) inp=m.text.replace(/<br>.*/,'');            // prefilled message waiting to be sent
      else if(m.type && t>=m.at-m.type-0.3 && t<m.at){                // customer typing it
        const k=Math.min(1,Math.max(0,(t-(m.at-m.type-0.3))/m.type)); inp=m.text.slice(0,Math.round(m.text.length*k));
      }
    }
    return {show:t>=m.at, inp, typing: m.who==='awc' && t>=m.at-m.typing && t<m.at};
  });
  await p.evaluate(([state,t])=>{
    let inp=null, typing=false;
    state.forEach((s,i)=>{document.getElementById('m'+i).style.display=s.show?'block':'none'; if(s.inp!==null) inp=s.inp; if(s.typing) typing=true;});
    document.getElementById('inp').innerHTML=inp?inp:'<span class="ph">Message</span>';
    const ty=document.getElementById('ty'); ty.style.display=typing?'block':'none';
    [...ty.children].forEach((d,j)=>d.style.opacity=0.35+0.65*((Math.sin(t*9-j*1.2)+1)/2));
    document.getElementById('st').textContent=typing?'typing…':'online';
  },[state,t]);
  // tap the send button just before each customer message is sent
  for(const m of MSGS){ if(m.who==='me' && Math.abs(t-(m.at-0.05))<0.017){
    const r=await p.evaluate(()=>{const b=document.getElementById('send').getBoundingClientRect();return {x:b.left+b.width/2,y:b.top+b.height/2}}); tap(r,'send'); } }
  await shot();
}

fs.writeFileSync(OUT+'/taps.json',JSON.stringify(taps)); fs.writeFileSync(OUT+'/log.txt',log.join('\n'));
console.log(log.join('\n')); console.log('frames',frame);
await b.close();})().catch(e=>{console.error('FAIL',e);fs.writeFileSync(OUT+'/taps.json',JSON.stringify(taps));process.exit(1)});
