import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
H=open(S+'/x9_00badf98.cpp').read(); J=[]
o='--g_01552a28_.m_40[_Stdstr]'
for q in ('--((s8*)&g_01552a28_)[_Stdstr + 40]','--((s8*)&g_01552a28_ + _Stdstr)[40]','--((s8*)&g_01552a28_)[40 + _Stdstr]','--*((s8*)&g_01552a28_ + 40 + _Stdstr)','--((St2*)((s8*)&g_01552a28_ + _Stdstr))->m_40[0]','--g2_01552a28_[_Stdstr].m_40','--((St3*)&g_01552a28_)->m_40[_Stdstr]'):
  J.append((H.replace(o,q).replace('extern "C" void fn_00badbb0','struct St2 { u32 z[10]; s8 m_40[8]; }; struct __attribute__((packed)) St3 { s8 z[40]; s8 m_40[8]; }; struct St4 { s8 m_40; s8 z[0]; }; extern St4 g2_01552a28_[];\nextern "C" void fn_00badbb0',1),q))
for g in ('struct St_{ s8 z[40]; s8 m_40[8]; }','struct St_{ s8 z[4]; s8 y[36]; s8 m_40[8]; }','struct St_{ u16 z[20]; s8 m_40[8]; }'):
  x=re.sub(r'struct St_\S* \{[^}]*\}',g.replace('St_','St_00badf98 '),H,1); J.append((x,g))
for a,s in (('00badf98','D0'),('00bae268','D2'),('00bae118','D1')):
  sy='_ZN17ios_base_00badf98%sEv'%s; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
