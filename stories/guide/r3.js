const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const D=__dirname;const VT=fs.readFileSync(path.join(D,'r.js'),'utf8').match(/const VT=`([\s\S]*?)`;/)[1];
(async()=>{const [,,dev,mode,arg,out]=process.argv;const m=dev==='m';const b=await chromium.launch();const p=await b.newPage({viewport:m?{width:1080,height:1920}:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',c=>console.log(c.text()));await p.addInitScript(VT);await p.addInitScript('window.C='+fs.readFileSync(path.join(D,'cues.json'),'utf8'));
await p.route('**/*',r=>{const f=path.join(D,decodeURIComponent(new URL(r.request().url()).pathname));fs.existsSync(f)?r.fulfill({path:f}):r.abort()});
await p.goto('http://g.local/stage3.html?'+dev);await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>init());const N=await p.evaluate(()=>Math.round(TOTAL*30));fs.mkdirSync(out,{recursive:true});
let want;if(mode==='s')want=new Set(arg.split(',').map(t=>Math.round(t*30)));else{const[a,z]=arg.split('-').map(Number);want=new Set();for(let i=a;i<Math.min(z,N);i++)want.add(i)}
const last=Math.max(...want);for(let f=0;f<=last;f++){const w=want.has(f);await p.evaluate(w=>step(w),w);if(w)await p.screenshot({path:`${out}/${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:94})}
await b.close()})();
