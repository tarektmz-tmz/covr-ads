const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const D=__dirname;
const VT=`if(window!==top){let T=0,id=1e6;const tm=new Map(),st=new WeakMap();let rq=[];performance.now=()=>T;window.requestAnimationFrame=f=>{rq.push(f);return ++id};window.setTimeout=(f,d=0,...a)=>{tm.set(++id,{f:()=>f(...a),at:T+d});return id};window.setInterval=(f,d,...a)=>{tm.set(++id,{f:()=>f(...a),at:T+d,ev:d});return id};window.clearTimeout=window.clearInterval=i=>tm.delete(i);let s=7;Math.random=()=>(s=s*16807%2147483647)/2147483647;
window.__adv=dt=>{T+=dt;for(const[k,v]of[...tm])if(v.at<=T){if(v.ev)v.at+=v.ev;else tm.delete(k);v.f()}const q=rq;rq=[];q.forEach(f=>f(T));for(const a of document.getAnimations()){if(!st.has(a)){a.pause();st.set(a,T)}a.currentTime=T-st.get(a)}}}`;
(async()=>{const [,,mode,arg,out]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(VT);
await p.route('**/*',r=>{const f=path.join(D,decodeURIComponent(new URL(r.request().url()).pathname));fs.existsSync(f)?r.fulfill({path:f}):r.abort()});
await p.goto('http://g.local/story.html');await p.evaluate(()=>document.fonts.ready);const tot=await p.evaluate(()=>TOTAL);
if(mode==='s'){for(const t of arg.split(',')){await p.evaluate(t=>show(t),+t);await p.screenshot({path:`${out}/s_${t}.png`})}}
else{fs.mkdirSync(out,{recursive:true});const bs=await p.evaluate(()=>BEATS.map(b=>[b.s,b.d]));for(const n of arg.split(',')){const[s,d]=bs[n];for(let f=Math.ceil(s*30-1e-6);f<(s+d)*30-1e-6;f++){await p.evaluate(t=>show(t),f/30);await p.screenshot({path:`${out}/${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:94})}}}
console.log(mode,arg,tot);await b.close()})();
