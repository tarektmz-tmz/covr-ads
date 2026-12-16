const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('LOG',m.text()));
await p.goto('file://'+__dirname+'/reel.html');await p.evaluate(()=>document.fonts.ready);
const end=await p.evaluate(t=>window.init(t),fs.readFileSync(__dirname+'/'+(process.env.WORDS||'words.txt'),'utf8'));
console.log('end',end);
const ts=process.argv.slice(2).map(Number);
for(const t of ts){await p.evaluate(t=>window.render(t),t);await p.waitForTimeout(60);await p.screenshot({path:`st_${t}.jpg`,type:'jpeg',quality:70});}
await b.close()})();
