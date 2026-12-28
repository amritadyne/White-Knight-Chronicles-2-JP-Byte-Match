import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
H=open(S+'/x9_00badf98.cpp').read(); J=[]
H=re.sub(r' struct St_00badf98 \{.*?\}; extern St_00badf98 g_01552a28_;','@D@',H).replace('g_01552a28_.m_40','stdopens'); assert '@D@' in H
for d in ('static void* stdstr[10]; static s8 stdopens[10];','static s8 stdopens[10]; static void* stdstr[10];','void* stdstr[10]; s8 stdopens[10];','struct Zz { static void* stdstr[10]; static s8 stdopens[10]; }; void* Zz::stdstr[10]; s8 Zz::stdopens[10];','extern s8 g_01552a50_[];'):
  for u in ('','extern "C" int use(void* p) { for (int i = 0; i < 10; i++) if (stdstr[i] == p || stdstr[i] == 0) { stdstr[i] = p; ++stdopens[i]; return i; } return 0; }\n'):
    x=H.replace('@D@',d)
    if 'Zz' in d: x=x.replace('--stdopens','--Zz::stdopens'); u2=u.replace('stdstr[','Zz::stdstr[').replace('++stdopens','++Zz::stdopens')
    elif 'g_' in d: x=x.replace('--stdopens','--g_01552a50_'); u2=''
    else: u2=u
    J.append((x+u2,(d,u[:5])))
    J.append((x.replace('struct ios_base',u2+'struct ios_base',1),(d,u[:5],1)))
for a,s in (('00badf98','D0'),('00bae268','D2'),('00bae118','D1')):
  sy='_ZN17ios_base_00badf98%sEv'%s; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
