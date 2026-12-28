import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
H=open(S+'/x9_00bae268.cpp').read(); J=[]
o='--g_01552a28_.m_40[_Stdstr]'; assert o in H
H=H.replace('extern "C" void fn_00badbb0','struct St2 { s8 z[40]; s8 m_40; }; struct St5 { u32 z[10]; s8 m_40; }; extern s8 g3[] __asm__("g_01552a28"); extern "C" void fn_00badbb0',1)
for q in ('--((St2*)((s8*)&g_01552a28_ + _Stdstr))->m_40','--((St5*)((u32)&g_01552a28_ + _Stdstr))->m_40','--*(s8*)((u32)&g_01552a28_ + _Stdstr + 40)','--*(s8*)((int)&g_01552a28_ + _Stdstr + 40)','--*(g3 + _Stdstr + 40)','--(g3 + _Stdstr)[40]','--((St2*)&g3[_Stdstr])->m_40','--g3[_Stdstr + 40]','--*(s8*)(_Stdstr + (int)g3 + 40)','--*(s8*)(_Stdstr + 40 + (int)g3)'):
  J.append((H.replace(o,q),q))
  J.append((H.replace(o,'op(_Stdstr)').replace('struct ios_base','static inline int op(int _Stdstr) { return %s; }\nstruct ios_base'%q,1),q+' inl'))
for a,s in (('00bae268','D2'),):
  sy='_ZN17ios_base_00badf98%sEv'%s; T=run(a,sy,J,['-O2']); print([(x[0],x[1]) for x in T]); keep(a,sy,'u2',T,J)
