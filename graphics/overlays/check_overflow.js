// node check_overflow.js specs.json — проверка ширины текстовых блоков моушн-оверлея (nation_motion.html):
// каждые 0,5 с ищет видимые элементы с текстом, вылезающие за кадр 1080 px (поля 16 px); выдаёт отрезки, где переполнение держится ≥ 1 с (не кадр въезда)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const specs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
(async()=>{
  const b=await chromium.launch({executablePath:process.env.HYPERFRAMES_BROWSER_PATH||undefined});
  const pg=await b.newPage({viewport:{width:1080,height:1920}});
  await pg.goto('file://'+path.resolve(__dirname,'nation_motion.html'));await pg.evaluate(()=>document.fonts.ready.then(()=>1));
  let bad=0;
  for(const s of specs){
    await pg.evaluate(sp=>{window.setup(sp);return 1},s);await pg.evaluate(()=>document.fonts.ready.then(()=>1));
    const hits={};
    for(let t=0;t<s.dur;t+=0.5){
      await pg.evaluate(x=>{window.seek(x);return 1},t);
      const r=await pg.evaluate(()=>{const out=[];
        const vis=e=>{for(let n=e;n&&n!==document.body;n=n.parentElement){const c=getComputedStyle(n);if(c.display==='none'||c.visibility==='hidden'||+c.opacity<0.5)return false}return true};
        for(const e of document.querySelectorAll('body *')){
          if(!e.childNodes.length||![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;
          const q=e.getBoundingClientRect();if(!q.width||q.bottom<0||q.top>1920)continue;
          if((q.right>1064||q.left<16)&&vis(e))out.push(e.textContent.trim().slice(0,60)+` [${Math.round(q.left)}..${Math.round(q.right)}]`);
        }return out});
      for(const k of r){const key=k.replace(/ \[.*/,'');(hits[key]=hits[key]||[]).push([t,k])}
    }
    for(const [k,v] of Object.entries(hits)) if(v.length>=2){bad++;console.log(s.id,'ПЕРЕПОЛНЕНИЕ',v[0][0].toFixed(1)+'–'+v[v.length-1][0].toFixed(1)+' с',v[v.length-1][1])}
  }
  console.log('CHECKED',specs.length,'bad',bad);await b.close();
})();
