(()=>{
// Кадры мастерской «AI-менеджмент»: window.SPEC = {type, ...}.
// Геометрия та же, что у frame3 Нэйшн (bootcamp/nation_base.py): экран 1504×846 в (32,top), камера 320×320 в (1568,top), top=117.
// shot/cam в spec — только для превью (в уроке под рамку кладётся видео).
const esc=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;');
// *слово* → золотой акцент (1–3 слова)
const rich=s=>esc(s).replace(/\*([^*]+)\*/g,'<em>$1</em>');
const brand=(x,y,inv)=>`<div class="brand" style="position:absolute;left:${x}px;top:${y}px"><span class="n"${inv?' style="background:var(--ink);color:var(--yel)"':''}>Н</span>Нэйшн <span class="x">×</span> Scaling Club</div>`;
const bar=(x,y,w,p)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:6px;border-radius:3px;background:var(--line)"><div style="width:${Math.round((p||0)*100)}%;height:100%;border-radius:3px;background:var(--ink)"></div></div>`;
const Q=`<svg width="120" height="120" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v11H9l-5 4z"/><path d="M10 9.2a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9v.4"/><path d="M12 14.2h.01"/></svg>`;
const T={
// Пре-ролл (обложка урока = раскладка 1 дизайн-системы)
intro:s=>`<div class="paper"></div>
<div style="position:absolute;left:120px;top:120px" class="plate">Мастерская Александра Ларьяновского · AI-менеджмент</div>
<div style="position:absolute;left:120px;top:230px;width:930px"><h1 style="font-size:${s.tsize||100}px">${rich(s.title)}</h1>
${s.sub?`<div style="margin-top:44px;font-size:36px;line-height:1.4;color:var(--mut)">${esc(s.sub)}</div>`:''}</div>
<div style="position:absolute;left:120px;bottom:96px;display:flex;align-items:center;gap:28px"><span class="pill" style="font-size:36px;padding:18px 40px">${esc(s.date)}</span><span style="font-size:24px;color:var(--mut)">Нэйшн × Scaling Club</span></div>
<div style="position:absolute;left:1200px;top:0;width:720px;height:1080px;background:var(--warm)">${s.photo?`<img src="${s.photo}" style="width:100%;height:100%;object-fit:cover">`:''}</div>
<div class="card" style="position:absolute;left:1240px;bottom:40px;width:640px;padding:28px 28px">
<div style="font-weight:700;font-size:28px">Ведёт ${esc(s.lector)}</div><div style="margin-top:8px;font-size:22px;color:var(--mut)">${esc(s.org)}</div></div>`,
// Основная рамка урока: экран + колонка ведущего
frame:s=>{const y=s.top||117;return `<div class="paper"></div>
${brand(32,38)}
<div style="position:absolute;right:32px;top:44px;font-size:22px;color:var(--mut);font-weight:500">Урок ${esc(s.num)} · ${esc(s.topic)}</div>
<div style="position:absolute;left:28px;top:${y-4}px;width:1512px;height:854px;border-radius:19px;background:var(--line);box-shadow:var(--shadow)"></div>
<div style="position:absolute;left:32px;top:${y}px;width:1504px;height:846px;border-radius:16px;background:#E9E7E1;overflow:hidden">${s.shot?`<img src="${s.shot}" style="width:100%;height:100%;object-fit:cover">`:''}</div>
<div class="ph" style="position:absolute;left:1568px;top:${y}px;width:320px;height:320px">${s.cam?`<img src="${s.cam}">`:''}</div>
<div style="position:absolute;left:1568px;top:${y+344}px;width:320px">
<div style="font-weight:700;font-size:32px;line-height:1.12">${esc(s.lector).replace(' ','<br>')}</div>
<div style="margin-top:12px;font-size:20px;line-height:1.35;color:var(--mut)">${esc(s.org)}</div></div>
<div style="position:absolute;left:1568px;top:${y+560}px;width:320px;display:flex;flex-direction:column;gap:14px">
<div style="display:flex;align-items:center;gap:12px"><span class="num">${esc(s.ch)}</span><span class="lab">${esc(s.part||'часть')}</span></div>
<div style="font-weight:700;font-size:${s.chTitle.length>40?24:28}px;line-height:1.2;text-wrap:balance">${esc(s.chTitle)}</div></div>
${bar(1568,y+840,320,s.progress)}`},
// Заставка главы (раскладка 2): тёплый фон, крупный жёлтый номер
chapter:s=>`<div class="warm"></div>${brand(120,38)}
<div style="position:absolute;right:120px;top:44px;font-size:22px;color:var(--mut)">Урок ${esc(s.num)}</div>
<div style="position:absolute;left:120px;top:250px;font-weight:800;font-size:260px;line-height:1;letter-spacing:-.04em;color:var(--yel)">${String(s.n).padStart(2,'0')}</div>
<div style="position:absolute;left:120px;top:560px;width:1500px"><h1 style="font-size:92px">${rich(s.title)}</h1>
${s.sub?`<div style="margin-top:30px;font-size:34px;color:var(--mut);width:1300px;line-height:1.35">${esc(s.sub)}</div>`:''}</div>
<div style="position:absolute;left:120px;right:120px;bottom:80px;display:flex;gap:12px">${Array.from({length:s.total},(_,i)=>`<div style="flex:1;height:8px;border-radius:4px;background:${i<s.n?'var(--ink)':'var(--line)'}"></div>`).join('')}</div>`,
// Выноска в колонке (поверх главы): термин или цитата ведущего. kind: 'Термин' | 'Мысль' | 'Цифра'
side:s=>`<div class="card" style="position:absolute;left:1568px;top:${(s.top||117)+540}px;width:320px;height:306px;overflow:hidden;padding:22px 22px 24px;display:flex;flex-direction:column;gap:12px;border-left:8px solid var(--yel)">
<div class="lab">${esc(s.kind)}</div>
${s.term?`<div style="font-weight:800;font-size:32px;line-height:1.05;letter-spacing:-.02em">${esc(s.term)}</div>`:''}
<div style="font-weight:${s.term?500:700};font-size:${s.term?22:(s.text.length>90?24:27)}px;line-height:1.3">${s.term?'':'«'}${esc(s.text)}${s.term?'':'»'}</div>
${s.who?`<div style="font-size:17px;color:var(--mut);margin-top:auto">${esc(s.who)}</div>`:''}</div>`,
// Крупная цитата поверх нижней части экрана (выходит от левого края, лицо не закрывает)
quote:s=>`<div class="card" style="position:absolute;left:56px;top:${(s.top||117)+846-24-210}px;width:1456px;height:210px;display:flex;align-items:center;gap:36px;padding:0 56px;border-left:12px solid var(--yel)">
<div style="font-weight:800;font-size:${s.text.length>80?40:48}px;line-height:1.15;letter-spacing:-.02em;text-wrap:balance">«${rich(s.text)}»</div></div>`,
// Говорит участник: в окне камеры — «Из зала», без имён
qside:s=>{const y=s.top||117;return `<div style="position:absolute;left:1568px;top:${y}px;width:320px;height:320px;border-radius:14px;background:var(--warm);display:grid;place-items:center">${Q}</div>
<div style="position:absolute;left:1568px;top:${y+344}px;width:320px;height:180px;background:var(--paper)">
<div style="font-weight:700;font-size:32px;line-height:1.12">${esc(s.label||'Вопрос из зала')}</div>
<div style="margin-top:12px;font-size:20px;color:var(--mut)">${esc(s.sub||'Участник мастерской')}</div></div>`},
// Нет демонстрации и нет камеры: карточка ведущего в окне экрана
speakerbox:s=>{const y=s.top||117;return `<div style="position:absolute;left:32px;top:${y}px;width:1504px;height:846px;border-radius:16px;background:var(--warm);display:flex;align-items:center;gap:64px;padding:0 120px">
<div class="ph" style="width:380px;height:380px;flex:none">${s.photo?`<img src="${s.photo}">`:''}</div>
<div><div class="lab">Урок ${esc(s.num)}</div>
<div style="font-weight:800;font-size:60px;line-height:1.05;letter-spacing:-.02em;margin-top:18px;max-width:820px">${rich(s.title)}</div>
<div style="font-weight:700;font-size:32px;margin-top:40px">${esc(s.lector)}</div>
<div style="margin-top:10px;font-size:22px;color:var(--mut)">${esc(s.org)}</div></div></div>`},
// Фото ведущего в окне камеры (камера выключена)
camph:s=>`<div class="ph" style="position:absolute;left:1568px;top:${s.top||117}px;width:320px;height:320px"><img src="${s.photo}"></div>`,
// В демонстрации видно Zoom-окошко камеры ведущего — большая камера заменяется плашкой
camdemo:s=>{const y=s.top||117;return `<div style="position:absolute;left:1568px;top:${y}px;width:320px;height:320px;border-radius:14px;background:var(--warm);display:grid;place-items:center">
<svg width="120" height="120" viewBox="0 0 24 24" fill="none" stroke="#15161A" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" style="margin-top:-30px"><rect width="20" height="14" x="2" y="3" rx="2"/><line x1="8" x2="16" y1="21" y2="21"/><line x1="12" x2="12" y1="17" y2="21"/></svg>
<div class="lab" style="position:absolute;bottom:22px;color:var(--ink)">${esc(s.label||'Демонстрация')}</div></div>`},
// Плашка поверх окна Zoom / имени участника в демонстрации
plate:s=>`<div style="position:absolute;left:${s.x}px;top:${s.y}px;width:${s.w}px;height:${s.h}px;border-radius:${s.r??8}px;background:${s.bg||'var(--warm)'};display:flex;align-items:center;justify-content:center">${s.text===false?'':`<b style="font-weight:800;font-size:${s.fs||Math.min(30,Math.round(s.h*0.32))}px;letter-spacing:-.03em">Нэйшн × SC</b>`}</div>`,
// Домашнее задание (раскладка 11): чек-лист + следующая встреча
hw:s=>`<div class="paper"></div>${brand(120,38)}
<div style="position:absolute;left:120px;top:150px" class="lab">Домашнее задание · урок ${esc(s.num)}</div>
<div style="position:absolute;left:120px;top:200px;width:1000px"><h1 style="font-size:80px">${rich(s.title)}</h1>
${s.text?`<div style="margin-top:32px;font-size:30px;line-height:1.4;color:var(--mut)">${esc(s.text)}</div>`:''}</div>
<div style="position:absolute;left:1180px;top:200px;width:620px;display:flex;flex-direction:column;gap:16px">
${(s.items||[]).map((k,i)=>`<div class="card" style="display:flex;gap:18px;align-items:flex-start;padding:22px 24px"><span class="num">${i+1}</span><span style="font-size:25px;line-height:1.3;font-weight:600">${esc(k)}</span></div>`).join('')}</div>
${s.next?`<div style="position:absolute;left:120px;bottom:96px;display:flex;align-items:center;gap:24px"><span class="lab" style="color:var(--mut)">Следующая встреча</span><span class="pill" style="font-size:30px;padding:14px 32px">${esc(s.next)}</span></div>`:''}`,
// Финал (раскладка 12): жёлтый фон
end:s=>`<div class="yelbg"></div>${brand(120,38,1)}
<div style="position:absolute;left:120px;top:300px;width:1500px"><div style="font-size:28px;font-weight:600">Урок ${esc(s.num)} · ${esc(s.topic)}</div>
<h1 style="font-size:120px;margin-top:30px">${esc(s.title)}</h1>
${s.text?`<div style="margin-top:40px;font-size:34px;line-height:1.4;width:1300px">${esc(s.text)}</div>`:''}</div>
<div style="position:absolute;left:120px;bottom:96px;font-size:26px;font-weight:600">Мастерская Александра Ларьяновского · AI-менеджмент</div>`,
};
document.body.innerHTML=T[window.SPEC.type](window.SPEC);
})();
