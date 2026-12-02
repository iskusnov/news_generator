const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:820},deviceScaleFactor:1});
for(const f of ['d1','d2']){await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.waitForTimeout(400);await p.screenshot({path:f+'.png'});}await b.close();})();
