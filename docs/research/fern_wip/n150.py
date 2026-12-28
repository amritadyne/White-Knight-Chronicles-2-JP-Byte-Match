import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e8750c'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
i=x.index('Fu_%s o; '%a)+len('Fu_%s o; '%a); b=x[i:x.index(' d->rg(')]; st=[q+';' for q in b.split(';') if q.strip()]
import random; random.seed(3)
for p in range(len(st)):
  for q in range(len(st)):
    if p!=q: t=st[:]; e=t.pop(p); t.insert(q,e); J.append((x.replace(b,''.join(t)),(st[p],q)))
sy='_Z10f_%sP11Dp_%sii'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00cf2968'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
i=x.index('extern "C" void fn_00c922e8'); H=x[:i]+'extern "C" void fn_00c922e8(void*); static inline void rl(void* p) { fn_00c922e8(p); }\n'
ar='hkArray_X<Pr_X>'
for A in ('hkArray_X<Pr_X> m_12; Mp_X m_24; u32 y; Mp_X m_40;','struct Bv_X { hkArray_X<Pr_X> a; Mp_X b; u32 y; Mp_X c; } m_12;','struct Bv_X { hkArray_X<Pr_X> a; Mp_X b; u32 y; Mp_X c; ~Bv_X() {} } m_12;','struct Bw_X { hkArray_X<Pr_X> a; ~Bw_X() {} } m_12; Mp_X m_24; u32 y; Mp_X m_40;','struct Bw_X { hkArray_X<Pr_X> a; Mp_X b; } m_12; u32 y; Mp_X m_40;','Bt_X m_12; u32 y; Mp_X m_40;'):
  for bd in ('rl(m_8);','m_8->removeReference_();'):
   for bs in ('Tr_X','hkReferencedObject_X'):
    if 'remove' in bd: continue
    od='' if bs=='Tr_X' else ' void operator delete(void* p) { hkReferencedObject_X* b = static_cast<hkReferencedObject_X*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 22); }'
    J.append(((H+'struct OT_X : %s { hkReferencedObject_X* m_8; %s virtual ~OT_X(); virtual void o0();%s };\nOT_X::~OT_X() { %s }\n'%(bs,A,od,bd)).replace('X',a),(A,bs)))
sy='_ZN11OT_%sD0Ev'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
s=open('src/game/u1_00acb738.cpp').read()
for sy in ('_ZN10T_00acb738C1EPv','_ZN10T_00acb738C2EPv'):
  for t in ('00acb620','00acb738'): print(sy,run(t,sy,[(s,0)],['-O2']))
