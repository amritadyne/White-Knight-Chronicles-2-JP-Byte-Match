import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d15d30'; x=open(S+'/clm_%s.cpp'%a).read(); J=[]
i=x.index('struct Mp_%s {'%a); H=x[:i]
A=lambda s:s.replace('X',a)
body='hkArray_X<Ot_X*> a; for (Rs_X* r = c->fr(0, 0); r; r = c->fr(0, r)) stub_00d156d8(r, &a); for (Ot_X* k = c->nc(0, 0, 0); k; k = c->nc(0, 0, k)) { if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 4); a.m_data[a.m_size++] = k; } for (int i = 0; i < a.m_size; i++) { Ot_X* o = a[i]; char b[24]; MM(o->nm(b), o); }'
E='extern "C" void fn_01056a94(void*); static inline void* operator new(__SIZE_TYPE__, void* p) { return p; } static inline void* operator new(__SIZE_TYPE__, void* p, int) throw() { return p; }\n'
E0='extern "C" void fn_01056a94(void*);\n'
M1='struct Mp_X { u32 a[4]; void in() __asm__("fn_01056a94"); void ins(const char* k, void* v) __asm__("fn_01056a84"); }; static inline void i1(Mp_X* m) { if (m) m->in(); } static inline void i2(Mp_X* m) { m->in(); } static inline void i3(Mp_X& m) { m.in(); }\n'
B='struct Rb_X { virtual void v0(); }; struct Rg_X : Rb_X, Mp_X { virtual void v0(); Rg_X(Ct_X* c); };\n'
C='struct Rg_X { virtual void v0(); Mp_X m; Rg_X(Ct_X* c); };\n'
for h,p,mm in ((B,'i1(this);','ins'),(B,'i2(this);','ins'),(B,'i3(*this);','ins'),(B,'i2(static_cast<Mp_X*>(this));','static_cast<Mp_X*>(this)->ins'),(B,'fn_01056a94((Mp_X*)this);','ins'),(C,'i1(&m);','m.ins'),(C,'i2(&m);','m.ins'),(C,'if (c) m.in(); else m.in();','m.ins'),(C,'do { m.in(); } while (0);','m.ins'),(C,'for (int q = 0; q < 1; q++) m.in();','m.ins'),(C,'m.in(); goto e; e:','m.ins'),(C,'m.in(); { if (!this) return; }','m.ins')):
  J.append((H+A(E0+M1+h+'Rg_X::Rg_X(Ct_X* c) { %s %s }\n'%(p,body.replace('MM',mm))),(p,mm)))
M2=M1.replace('void in() __asm__("fn_01056a94");','Mp_X() __asm__("fn_01056a94");').split('static inline')[0]
sy='_ZN11Rg_%sC1EP11Ct_%s'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:20])
