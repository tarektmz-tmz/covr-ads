const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const go=async(dpr)=>{const c=await b.newContext({viewport:{width:1440,height:900},deviceScaleFactor:dpr});const p=await c.newPage();await p.goto('https://advancewatchco.ae/pages/rolex-buying-guide',{waitUntil:'domcontentloaded'});await p.waitForTimeout(5000);
 await p.addStyleTag({content:'*{scrollbar-width:none!important}'});
 await p.evaluate(()=>{for(const e of document.querySelectorAll('*')){if(getComputedStyle(e).position=='fixed'&&/JOIN NOW/i.test(e.innerText||''))e.style.display='none'}});return p};
await Promise.all([(async()=>{const p=await go(2);
 await p.evaluate(()=>document.querySelector('.mbgw').style.visibility='hidden');await p.screenshot({path:'tex/hero.png'});
 await p.evaluate(()=>scrollTo(0,740));await p.waitForTimeout(700);await p.screenshot({path:'tex/library.png'});
 await p.evaluate(()=>scrollTo(0,2060));await p.waitForTimeout(900);await p.screenshot({path:'tex/bonus.png'});
 await p.evaluate(()=>scrollTo(0,1370));await p.waitForTimeout(700);await p.screenshot({path:'tex/inside.png'})})(),
(async()=>{const p=await go(3);const L=await p.$$('a.mtl');await L[0].scrollIntoViewIfNeeded();for(let i=0;i<6;i++){await p.evaluate(i=>{const h=document.querySelector('.hs');h.style.scrollBehavior='auto';h.scrollLeft=i*310},i);await p.waitForTimeout(400);await L[i].screenshot({path:`tex/card${i}.png`,omitBackground:true})}})(),
(async()=>{const p=await go(4);await p.evaluate(()=>scrollTo(0,1380));await p.waitForTimeout(800);
 console.log(await p.evaluate(()=>[...document.querySelectorAll('#inside button,#inside img,#inside video')].map(e=>{const r=e.getBoundingClientRect();return e.tagName+' '+(e.getAttribute('aria-label')||e.src||'').slice(-60)+` ${r.x|0},${r.y|0} ${r.width|0}x${r.height|0}`}).join('\n')));
 const h=await p.$('.mbgw');await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(300);await h.screenshot({path:'tex/phone_hero.png',omitBackground:true})})()]);
await b.close()})()
