// Cartoon Tarek: returns SVG string. mouth: 0 closed,1 small,2 open,3 wide. blink 0..1
function faceSVG(mouth, blink, opts){
  opts=opts||{};
  const skin=opts.skin||'#f6efe6', ink='#111';
  const eyeH = 20*(1-blink)+1.5;
  const mouths=[
    // closed: gentle smile line in beard opening
    `<path d="M178 286 Q200 296 222 286" stroke="#f6efe6" stroke-width="7" fill="none" stroke-linecap="round"/>`,
    `<path d="M176 283 Q200 281 224 283 Q218 300 200 302 Q182 300 176 283Z" fill="#2a0d0d" stroke="#f6efe6" stroke-width="5"/><path d="M182 285 Q200 284 218 285 L216 290 Q200 291 184 290Z" fill="#fff"/>`,
    `<path d="M172 281 Q200 277 228 281 Q224 314 200 317 Q176 314 172 281Z" fill="#2a0d0d" stroke="#f6efe6" stroke-width="5"/><path d="M178 283 Q200 280 222 283 L220 291 Q200 293 180 291Z" fill="#fff"/><path d="M186 306 Q200 300 214 306 Q208 313 200 313 Q192 313 186 306Z" fill="#c0504d"/>`,
    `<path d="M168 279 Q200 274 232 279 Q228 326 200 329 Q172 326 168 279Z" fill="#2a0d0d" stroke="#f6efe6" stroke-width="5"/><path d="M175 281 Q200 277 225 281 L223 291 Q200 294 177 291Z" fill="#fff"/><path d="M184 315 Q200 306 216 315 Q210 324 200 324 Q190 324 184 315Z" fill="#c0504d"/>`
  ];
  // curls on top of hair
  let curls='';
  const cx=[118,140,163,186,209,232,255,278,296, 128,152,176,200,224,248,272, 140,166,192,218,244,266];
  const cy=[118,100, 88, 80, 78, 82, 90,104,124, 132,116,104,100,102,110,124, 146,134,128,128,134,146];
  for(let i=0;i<cx.length;i++){
    curls+=`<path d="M${cx[i]-11} ${cy[i]+4} q4 -15 14 -9 q8 6 -2 12" stroke="#6b6b6b" stroke-width="3.5" fill="none" stroke-linecap="round"/>`;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 420" width="100%" height="100%">
  <!-- shirt -->
  <path d="M60 420 Q70 372 150 352 L250 352 Q330 372 340 420Z" fill="#141414" stroke="${ink}" stroke-width="7"/>
  <path d="M164 352 Q200 378 236 352" stroke="#3a3a3a" stroke-width="6" fill="none"/>
  <!-- neck -->
  <path d="M168 318 L168 356 Q200 372 232 356 L232 318Z" fill="${skin}" stroke="${ink}" stroke-width="7"/>
  <!-- ears -->
  <path d="M108 196 Q84 188 86 216 Q90 246 116 248" fill="${skin}" stroke="${ink}" stroke-width="7"/>
  <path d="M292 196 Q316 188 314 216 Q310 246 284 248" fill="${skin}" stroke="${ink}" stroke-width="7"/>
  <path d="M100 210 Q96 222 106 232" stroke="${ink}" stroke-width="4" fill="none"/><path d="M300 210 Q304 222 294 232" stroke="${ink}" stroke-width="4" fill="none"/>
  <!-- face -->
  <path id="fo" d="M110 150 Q108 110 150 98 L250 98 Q292 110 290 150 L290 238 Q288 296 246 330 Q200 356 154 330 Q112 296 110 238Z" fill="${skin}"/>
  <!-- fade sides -->
  <path d="M110 176 L110 140 Q112 118 130 110 L128 170Z" fill="#8b8b8b" opacity=".55"/>
  <path d="M290 176 L290 140 Q288 118 270 110 L272 170Z" fill="#8b8b8b" opacity=".55"/>
  <!-- beard -->
  <path d="M110 196 L110 238 Q112 296 154 330 Q200 356 246 330 Q288 296 290 238 L290 196 L280 202 Q276 236 262 252 Q244 262 230 262 Q214 258 200 260 Q186 258 170 262 Q156 262 138 252 Q124 236 120 202Z" fill="${ink}"/>
  <path d="M110 150 Q108 110 150 98 L250 98 Q292 110 290 150 L290 238 Q288 296 246 330 Q200 356 154 330 Q112 296 110 238Z" fill="none" stroke="${ink}" stroke-width="7"/>
  <path d="M122 206 Q128 238 142 250 Q170 264 200 260 Q230 264 258 250 Q272 238 278 206" stroke="#555" stroke-width="3" fill="none"/>
  <!-- beard texture -->
  <path d="M140 300 l6 -6 M160 318 l6 -6 M240 318 l-6 -6 M258 300 l-6 -6 M200 332 l0 -8" stroke="#444" stroke-width="3"/>
  <!-- mustache -->
  <path d="M158 274 Q170 258 200 262 Q230 258 242 274 Q226 270 200 273 Q174 270 158 274Z" fill="${ink}"/>
  <!-- mouth -->
  ${mouths[mouth]}
  <!-- nose -->
  <path d="M200 196 L193 236 Q200 243 210 237" stroke="${ink}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- eyes -->
  <g>
   <path d="M142 194 Q164 ${194-eyeH} 186 194 Q164 ${194+eyeH*0.55} 142 194Z" fill="#fff" stroke="${ink}" stroke-width="5"/>
   <path d="M214 194 Q236 ${194-eyeH} 258 194 Q236 ${194+eyeH*0.55} 214 194Z" fill="#fff" stroke="${ink}" stroke-width="5"/>
   ${blink<0.6?`<circle cx="165" cy="190" r="${9*(1-blink)}" fill="${ink}"/><circle cx="237" cy="190" r="${9*(1-blink)}" fill="${ink}"/><circle cx="168" cy="187" r="2.2" fill="#fff"/><circle cx="240" cy="187" r="2.2" fill="#fff"/>`:''}
  </g>
  <!-- brows -->
  <path d="M138 170 Q160 158 186 166 L186 174 Q160 168 140 178Z" fill="${ink}"/>
  <path d="M262 170 Q240 158 214 166 L214 174 Q240 168 260 178Z" fill="${ink}"/>
  <!-- hair -->
  <path d="M106 160 Q96 118 118 96 Q140 66 186 64 Q232 58 266 74 Q300 92 298 128 Q300 146 292 162 Q286 140 270 132 Q244 146 214 138 Q186 148 158 138 Q130 146 112 166Z" fill="${ink}"/>
  ${curls}
</svg>`;
}
if(typeof module!=='undefined') module.exports={faceSVG};
