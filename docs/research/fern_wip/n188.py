import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d15d30'; x=open(S+'/clm_%s.cpp'%a).read(); J=[]
i=x.index('static inline void go_%s('%a); H=x[:i]
A=lambda s:s.replace('X',a)
T=lambda c1,c2,c3,c4,pre:'%s hkArray_X<Ot_X*> a; for (Rs_X* r = %s->fr(0, 0); r; r = %s->fr(0, r)) stub_00d156d8(r, &a); for (Ot_X* k = %s->nc(0, 0, 0); k; k = %s->nc(0, 0, k)) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = k; } for (int i = 0; i < a.m_size; i++) { Ot_X* o = a[i]; char b[24]; m.ins(o->nm(b), o); }'%(pre,c1,c2,c3,c4)
hh='((Ct_X*)h)'
P=[]
for c in itertools.product(('c',hh),repeat=4): P.append(T(*c,pre='u32 h = (u32)c;'))
for c in itertools.product(('c','d'),repeat=4): P.append(T(*c,pre='Ct_X* d = c;'))
for c in itertools.product(('c','((Ct_X*)(u32)h)'),repeat=4): P.append(T(*c,pre='u64 h = (u32)c;'))
for c in itertools.product(('c','((Ct_X*)(u32)h)'),repeat=4): P.append(T(*c,pre='int h = (int)c;'))
for p in P:
  J.append((H+A('Rg_X::Rg_X(Ct_X* c) { %s }\n'%p),p[:30]+re.sub(r'stub.*?nc','',p)[60:190]))
sy='_ZN11Rg_%sC1EP11Ct_%s'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:4])
