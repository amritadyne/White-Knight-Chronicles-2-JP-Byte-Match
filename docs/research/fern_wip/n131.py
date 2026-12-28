import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00cda9b8'; base=open(S+'/ty/00cda9b8_004.cpp').read(); base=base.split('\n',1)[1] if base.startswith('// flags') else base
i=base.index('bool f_00cda9b8'); J=[]
for t in ('int','u32','bool'):
  for h in ('bool wq(const void* a, const void* b) { if (w7(a, b)) return 1; return 0; }','int wq(const void* a, const void* b) { if (w7(a, b)) return 1; return 0; }','bool wq(const void* a, const void* b) { return w7(a, b) != 0; }'):
    for r in ('return t->m_24->wq(t->v7(), b) ? 0 : 1;','return !t->m_24->wq(t->v7(), b);','if (t->m_24->wq(t->v7(), b)) return 0; return 1;'):
      y=base[:i].replace('virtual bool w7(const void*, const void*);','virtual %s w7(const void*, const void*); %s'%(t,h))+'bool f_00cda9b8(T* t, const void* b) { t->v13(); %s }\n'%r
      J.append((y,(t,h,r)))
sy='_Z10f_00cda9b8P1TPKv'; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00ddbe74'; J=[]
for rt in ('void*','u32'):
    J.append(('#include "wkc2.h"\nstruct E { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual %s v6(void*); }; struct O { u32 z[4]; E m_16; }; struct T { u32 z[8]; O* m_32; void** m_36; }; %s f_%s(T* t, int i) { return t->m_32->m_16.v6(t->m_36[i]); }\n'%(rt,rt,a),rt))
sy='_Z10f_%sP1Ti'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00fcec58'; J=[]
for c in ('d.c[0] = s.c[0]; d.c[1] = s.c[1]; d.c[2] = s.c[2]; d.c[3] = s.c[3];','d.r = s.r; d.t = s.t;','for (int i = 0; i < 4; i++) d.c[i] = s.c[i];','const V* p = s.c; V* q = d.c; *q++ = *p++; *q++ = *p++; *q++ = *p++; *q = *p;','d.c[0].set(s.c[0]); d.c[1].set(s.c[1]); d.c[2].set(s.c[2]); d.c[3].set(s.c[3]);','d.r.a = s.r.a; d.r.b = s.r.b; d.r.c = s.r.c; d.t = s.t;'):
  for vd in ('struct V { float x, y, z, w; void set(const V& o) { x = o.x; y = o.y; z = o.z; w = o.w; } };','struct V { float x, y, z, w; V() {} V& operator=(const V& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } void set(const V& o) { *this = o; } };'):
      k='M2' if 'd.r' in c else 'Mc'
      J.append(('#include "wkc2.h"\n%s struct R3 { V a, b, c; R3& operator=(const R3& o) { a = o.a; b = o.b; c = o.c; return *this; } }; struct M2 { R3 r; V t; };\nstruct Mc { V c[4]; }; \nextern "C" void fn_%s(const %s& s, %s& d) { %s }\n'%(vd,a,k,k,c),(c,vd[:60])))
sy='fn_'+a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00c855d0'; J=[]
for ro in ('R','H'):
  for vd in ('if (b) fn_00bc8190(b); e = 0; b = 0; c = 0;','if (b) { fn_00bc8190(b); } b = 0; c = 0; e = 0;'):
   for md in (0,1):
    J.append(('#include "wkc2.h"\nextern "C" { void fn_00bc8190(void*) throw(); }\nstruct M { ~M() __asm__("fn_00b89af8"); u32 z[9]; };\nstruct Ve { u32 a; void* b; void* c; void* e; ~Ve() { %s } };\nstruct R { static void operator delete(void* p) __asm__("fn_00bc8190"); virtual ~R() {} }; struct H : R {};\nstruct B : %s { M m; %s virtual ~B() {} }; struct T_%s : B { %s virtual ~T_%s(); }; T_%s::~T_%s() {}\n'%(vd,ro,'Ve v;' if md==0 else '',a,'' if md==0 else 'Ve v;',a,a,a),(ro,vd,md)))
sy='_ZN10T_%sD0Ev'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J); run('00c85680','_ZN10T_%sD1Ev'%a,J,['-O2'])
