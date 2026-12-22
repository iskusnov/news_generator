import sys;sys.path.insert(0,'../../../pipeline');from shorts_dens import *
l=L(); t=l.t
s='s01_utopiya'
l.split(s,t(s,'и',17),A('tx',t='ощущение, что моделька всё делает за меня',sz=50,x=CX,y=160,at=t(s,'ощущение',17),enter='pop'),A('tx',t='утопия',sz=120,c='a',x=CX,y=380,at=t(s,'утопия.',20),enter='pop'),out=t(s,'То',23))
l.split(s,t(s,'за',29),A('card',i='wrench',t='доделываю за клиентов их продукты',x=CX,y=130,at=t(s,'клиентов'),enter='drop'),A('pill',t='навайбкожены — много нюансов',c='r',x=CX,y=330,at=t(s,'нюансов'),enter='up'),out=t(s,'все-таки'))
l.add(s,5,A('pill',t='к агентам — с инженерным подходом',x=300,y=230,at=t(s,'агентам'),enter='drop'))
s='s02_plan_drugie_agenty'
l.split(s,t(s,'И',4),A('ic',i='list-checks',c='a',t='набор правил',z=170,x=CX,y=200,at=t(s,'правил,'),enter='pop',bob=6),A('pill',t='которые вы должны принять',x=CX,y=460,at=t(s,'принять.'),enter='up'),out=t(s,'То',7))
s='s03_prava_ne_promptom'
i=l.cut(s,t(s,'Ну',22))
l.add(s,i,A('card',i='key-round',t='какой-то набор прав',x=CX,y=230,at=t(s,'набор'),enter='up'),A('tx',t='чтобы LLM не обращалась, куда не хотим',sz=46,x=CX,y=420,at=t(s,'обращалась'),enter='up'))
l.setpos(s,i,'беда с правами',y=90)
l.split(s,t(s,'и',37),A('ic',i='container',c='a',t='контролировать рантайм агента',z=150,x=CX,y=180,at=t(s,'контролировать'),bob=5),A('pill',t='средствами ОС и контейнера',x=CX,y=420,at=t(s,'контейнера,'),enter='up'),out=t(s,'вместо'))
s='s04_reestr_navykov'
l.add(s,1,A('pill',t='куча MCP насоздано, куча агентов',c='w',x=CX,y=55,at=t(s,'куча',15),enter='up'))
l.setpos(s,1,'улучшаете один, а не каждый свой',y=600) if False else None
s='s05_svoy_setevoy_stek'
l.add(s,1,A('pill',t='«какая-то фигня — начну решать»',x=760,y=250,at=t(s,'фигня,'),enter='up'))
l.save()
l=L(); t=l.t
s='s05_svoy_setevoy_stek'
k=[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='steps'][0]
l.add(s,1,A('pill',t='суммаризация прошла',c='w',x=760,y=480,at=t(s,'Что',19)-0.3,enter='up')) if False else None
l.S[s]['scenes'][k]['items'].sort(key=lambda e:e['at'])
s='s06_skill_cherez_mcp'
l.add(s,1,A('pill',t='единственный вариант без инженерии',c='w',x=CX,y=420,at=t(s,'единственный',12),enter='up'))
k=[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='steps'][0]
l.add(s,k,I('обращаешься в MCP','plug',t(s,'обращаешься',45)))
l.S[s]['scenes'][k]['items'].sort(key=lambda e:e['at'])
s='s07_escape_vmesto_kompakta'
l.add(s,1,A('pill',t='не надо чистить сессию',c='w',x=280,y=440,at=t(s,'чистить',10),enter='up'),A('tx',t='гораздо эффективнее',sz=50,c='a',x=800,y=440,at=t(s,'эффективнее',10),enter='pop'))
k=[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='steps'][0]
l.add(s,k,I('прогоняем через рефразеры','refresh-cw',t(s,'рефразеры')))
l.S[s]['scenes'][k]['items'].sort(key=lambda e:e['at'])
s='s08_bez_testov_rukami'
l.add(s,2,A('pill',t='какие-то правки иногда вношу',c='w',x=CX,y=60,at=t(s,'правки',23),enter='drop'))
l.setpos(s,2,'чётко по плану — не очень',y=200); l.setpos(s,2,'что-то добавить в guardrail',y=400)
k=[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='steps'][0]
l.add(s,k,I('автотестов нет','ban',t(s,'Автотестов',15),'x'))
l.S[s]['scenes'][k]['items'].sort(key=lambda e:e['at'])
s='s09_tri_popytki'
k=[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='steps'][-1]
i=l.cut(s,t(s,'какие-то',52))
l.S[s]['scenes'][i+1]={'kind':'stage','at':l.S[s]['scenes'][i+1]['at'],'out':l.S[s]['scenes'][i+1]['out'],'actors':[
 A('ic',i='refresh-cw',c='g',t='какие-то классы — повторять',z=130,x=270,y=200,at=t(s,'переповторять',52),bob=5),
 A('ic',i='ban',c='r',t='какие-то — нельзя',z=130,x=810,y=200,at=t(s,'не',56),enter='right',bob=5),
 A('tx',t='всё прописывается в политике',sz=56,c='a',x=CX,y=470,at=t(s,'прописывается'),enter='pop')]}
s='s10_kakoy_inzhener_nuzhen'
i=l.cut(s,t(s,'если',11))
l.add(s,i+1,A('pill',t='не можешь заставить свою модельку',c='w',x=CX,y=150,at=t(s,'если',11)+0.05,enter='drop'),A('tx',t='тогда и разработчик не очень-то нужен',sz=52,c='a',x=CX,y=360,at=t(s,'разработчик',11),enter='pop'))
l.add(s,i+2,A('pill',t='DeepSeek + harness как есть',x=CX,y=490,at=t(s,'DeepSeek',30),enter='up'))
l.setpos(s,i+2,'обёртка вокруг своей модельки',y=440) if False else None
l.save()

l=L()
s='s10_kakoy_inzhener_nuzhen'
k=[i for i,x in enumerate(l.S[s]['scenes']) if any(e.get('t')=='взять как есть — толку нет' for e in x.get('actors',[]))][0]
l.setpos(s,k,'взять как есть — толку нет',y=570)
s='s07_escape_vmesto_kompakta'
k=[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='steps'][0]
print('s07 items',len(l.S[s]['scenes'][k]['items']))
s='s05_svoy_setevoy_stek'
k=[i for i,x in enumerate(l.S[s]['scenes']) if x['kind']=='steps'][0]
print('s05 items',len(l.S[s]['scenes'][k]['items']))
l.save()
