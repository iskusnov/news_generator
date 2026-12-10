import re,json
W='/home/claude/work/b1103/w/'
raw=open(W+'raw.md').read().strip().split('\n\n')
ch=json.load(open(W+'chapters_src.json'))
cuts=json.load(open(W+'semantic.json'))
cuts=[c if isinstance(c,list) else [c['from'],c['to']] for c in (cuts if isinstance(cuts,list) else cuts['cuts'])]
FILL=r'\b(ну вот|ну|вот|как бы|типа|короче|э+|м+|ээ+|эм+|а-а|соответственно,? )\b'
def clean(t):
    t=re.sub(r'\b(ну|вот|как бы|типа|э+|эм+|м+)\b[ ,]*',' ',t,flags=re.I)
    t=re.sub(r'\b(\w+)( \1\b)+',r'\1',t,flags=re.I)  # повторы слов
    t=re.sub(r'\s+([,.?!])',r'\1',t); t=re.sub(r'\s{2,}',' ',t).strip(' ,')
    return t[:1].upper()+t[1:] if t else t
def ts(s): h,m,x=map(int,s.split(':')); return h*3600+m*60+x
out=['# Транскрипт урока 6 · 03.11.2026 · Разработка агентов','',
'**Буткемп AI Nation, 3-й поток.** Ведущие — Михаил Овчинников (разбор ДЗ) и Николай Барышников. Запись — 6 частей с платформы (3:53:04 после склейки, у 4-й части убран повтор 30 с); спикеры — по расшифровке Zoom (выровнена по словам Whisper), текст — Whisper (Groq), таймкоды — время склеенной записи.',
'Рабочий транскрипт для проверки: слова-паразиты и повторы убраны автоматически, текст в остальном — как распознано (неточности распознавания возможны). Участники — по именам из Zoom (в видео и материалах для студентов имён нет).','']
ci=0; part=None
for p in raw:
    m=re.match(r'`(\d\d:\d\d:\d\d)` (.*)',p,re.S)
    if not m: continue
    t=ts(m.group(1)); body=m.group(2)
    while ci<len(ch) and ch[ci]['t']<=t+0.5:
        if ch[ci]['part']!=part: part=ch[ci]['part']; out+=['## '+part,'']
        out+=['### '+ch[ci]['n']+' '+ch[ci]['title'],'']; ci+=1
    sp=re.match(r'(\*\*[^*]+:\*\* )(.*)',body,re.S)
    pre,txt=(sp.group(1),sp.group(2)) if sp else ('',body)
    txt=clean(txt)
    if not txt: continue
    cut=any(a-1<=t<b for a,b in cuts)
    out.append(f'`{m.group(1)}` '+('*(вырезано из видео)* ' if cut else '')+pre+txt); out.append('')
open(W+'transcript_2026-11-03.md','w').write('\n'.join(out))
print(len(out), ci, len(ch))
