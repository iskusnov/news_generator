// node render_list.js list.json — [{out, spec, alpha}] → PNG 1920×1080 (alpha: прозрачный фон). Шаблон мастерской «AI-менеджмент».
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const L=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const page=path.join(__dirname,'_page.html');
(async()=>{const b=await chromium.launch({executablePath:process.env.HYPERFRAMES_BROWSER_PATH||undefined});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
for(const it of L){fs.writeFileSync(page,`<html><head><meta charset="utf-8"><link rel="stylesheet" href="masterskaya.css"></head><body><script>window.SPEC=${JSON.stringify(it.spec)};</script><script src="masterskaya.js"></script></body></html>`);
await p.goto('file://'+page);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(120);fs.mkdirSync(path.dirname(it.out),{recursive:true});
await p.screenshot({path:it.out,omitBackground:!!it.alpha});}
fs.unlinkSync(page);await b.close();console.log('rendered',L.length);})();
