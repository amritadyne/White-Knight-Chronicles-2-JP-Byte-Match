import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d173d8'; x=open(S+'/x9_%s.cpp'%a).read(); x=x.replace('int p = 0','const Pr_%s* p'%a); J=[]
i=x.index('struct Mp_%s;'%a); H=x[:i]
for w in range(8):
  c='const Pr_X*'
  mp='struct Mp_X { u32 a[4]; }; extern "C" { void fn_01056a84(Mp_X& m, const char* k, const char* v); void fn_01056a94(Mp_X* m, %s p); void fn_00cee8ac(void*, const void*); }\n'%(('const void*','const Pr_X*','u32','int')[w%4])
  mm='struct Mq_X : Mp_X { Mq_X(const Pr_X* p) { fn_01056a94(this, %sp); } };\n'%('(u32)' if w%4==2 else '(int)' if w%4==3 else '')
  for r in ('r(p);','if (p) for (int i = 0; p[i].a; i++) { fn_01056a84(m_44, p[i].a, p[i].b); fn_01056a84(m_60, p[i].b, p[i].a); }'):
   for sub in (0,1):
    ctor='m_44(p), m_60(p) { ' if w<4 else '{ '
    M='Mq_X' if w<4 else 'Mp_X'
    if w>=4:
      ar={2:'(u32)p',3:'(int)p'}.get(w%4,'p'); r2='fn_01056a94(&m_44, %s); fn_01056a94(&m_60, %s); '%(ar,ar)+r
    else: r2=r
    t=mp+mm+'struct Ba_X { virtual void v0(); u32 z[7]; Ba_X(const void* q) __asm__("fn_00cee8ac"); }; struct BR_X : Ba_X { hkArray_X<int> m_32; %s m_44, m_60; void r(const Pr_X* p) { if (p) { for (int i = 0; p[i].a; i++) { fn_01056a84(m_44, p[i].a, p[i].b); fn_01056a84(m_60, p[i].b, p[i].a); } } } BR_X(%sPr_X* p, const void* q); virtual void v0(); };\nBR_X::BR_X(%sPr_X* p, const void* q) : Ba_X(q)%s%s }\n'%(M,'const ' if not sub else '','const ' if not sub else '',', ' if w<4 else ' ',ctor+r2)
    J.append(((H+t.replace('_X','_'+a)),(w,r[:5],sub)))
for sy in ('_ZN11BR_%sC1EPK11Pr_%sPKv'%(a,a),'_ZN11BR_%sC1EP11Pr_%sPKv'%(a,a)):
  R=run(a,sy,J,HF)
