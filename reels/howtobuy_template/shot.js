const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(const n of (process.argv[3]||'A,B,C').split(',')){await p.goto('file://'+process.argv[2]+'/slide_'+n+'.html');await p.waitForTimeout(800);await p.screenshot({path:process.argv[2]+'/slide_'+n+'.jpg',type:'jpeg',quality:93});}
await b.close()})();
