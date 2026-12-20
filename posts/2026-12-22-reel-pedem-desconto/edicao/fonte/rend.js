const {chromium}=require('playwright');(async()=>{const[m,n,dir,only]=process.argv.slice(2);const fs=require('fs');fs.mkdirSync(dir,{recursive:true});
const b=await chromium.launch();const L=only?only.split(',').map(x=>Math.round(x*24)):[...Array(+n).keys()];const k=only?1:3;
await Promise.all([...Array(k).keys()].map(async i=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+process.cwd()+'/cena.html?m='+m);await p.evaluate(()=>document.fonts.ready);
for(const f of L.filter(f=>only||f%k==i)){await p.evaluate(t=>set(t),f/24+1e-4);await p.screenshot({path:`${dir}/${String(f).padStart(4,'0')}.png`,omitBackground:true})}}));await b.close()})()
