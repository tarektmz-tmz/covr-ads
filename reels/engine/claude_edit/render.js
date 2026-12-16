const {chromium}=require('playwright');const fs=require('fs');
const FPS=30, N=+process.env.N||4, WORDS=process.env.WORDS||'words.txt', OUT=process.env.OUT||'frames';
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
const txt=fs.readFileSync(__dirname+'/'+WORDS,'utf8');
let total;{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/reel.html');total=Math.ceil(await p.evaluate(t=>window.init(t),txt)*FPS);await p.close()}
console.log('frames',total);
await Promise.all([...Array(N).keys()].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/reel.html');await p.evaluate(()=>document.fonts.ready);await p.evaluate(t=>window.init(t),txt);
 for(let f=w;f<total;f+=N){await p.evaluate(t=>window.render(t),f/FPS);await p.screenshot({path:`${OUT}/f_${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:88});}
}));await b.close()})();
