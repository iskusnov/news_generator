import json
SH={int(k):v for k,v in json.load(open('../sh.json')).items()};E=json.load(open('../edl2.json'))
T={0:'С чего всё начинается',1:'Кто ведёт',2:'Не промпты, а менеджмент',3:'Три ступени',4:'Личный штаб',5:'Безопасность: что агенту можно',6:'Причина 1: нет квитанции',7:'Причина 2: вы делаете работу за ИИ',8:'Реестр задач и три уровня контроля',9:'Как живут правила',10:'Ответы на вопросы',11:'Домашнее задание'}
st={0:0,1:SH[99],**{i:SH[100+i] for i in range(2,12)}};end=E[-1]['rec']+E[-1]['nf']/25
f=lambda t:f"{int(t//3600)}:{int(t%3600//60):02d}:{int(t%60):02d}"
open('job/glavy.txt','w').write('\n'.join(f"{f(st[i])} {T[i]}" for i in range(12))+'\n')
m=';FFMETADATA1\ntitle=Урок 1. Готово — это когда виден результат\nartist=Мастерская Александра Ларьяновского · AI-менеджмент\n'
for i in range(12): m+=f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(st[i]*1000)}\nEND={int((st.get(i+1,end))*1000)}\ntitle={T[i]}\n"
open('job/chapters.ffmeta','w').write(m);print(open('job/glavy.txt').read())
