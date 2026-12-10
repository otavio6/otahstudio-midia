const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path');
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'});
for(const [f,w,h] of [['lista',1000,640],['pessoal',1000,560],['carta',1000,640]]){const p=await b.newPage({viewport:{width:w,height:h}});
await p.goto('file://'+path.resolve(__dirname,f+'.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.screenshot({path:path.resolve(__dirname,'..',f+'.png'),omitBackground:true});}
await b.close();console.log('ok')})();
