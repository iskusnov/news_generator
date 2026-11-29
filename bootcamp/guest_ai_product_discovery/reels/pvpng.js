// кадры pv спеки в PNG с альфой (1080×1920) — для сборки контрольных листов поверх базы
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const path=require('path');
const [,,specFile,outDir,tpl]=process.argv;const only=process.env.ONLY?process.env.ONLY.split(','):null;
(async()=>{const specs=JSON.parse(fs.readFileSync(specFile,'utf8')).filter(s=>!only||only.includes(s.id));
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+path.resolve('/home/claude/news_generator/graphics/overlays',tpl||'nation_motion.html'));await pg.evaluate(()=>document.fonts.ready.then(()=>1));
 for(const s of specs){await pg.evaluate(sp=>{window.setup(sp);return 1},s);await pg.evaluate(()=>document.fonts.ready.then(()=>1));
  const ts=process.env.TS?process.env.TS.split(',').map(Number):s.pv;fs.mkdirSync(outDir,{recursive:true});
  for(const t of ts){await pg.evaluate(t=>{window.seek(t);return 1},t);await pg.screenshot({path:path.join(outDir,`${s.id}_${t.toFixed(2)}.png`),omitBackground:true})}}
 await b.close()})();
