import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00cc2e68'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('void f_'); J=[]
x=x.replace('extern __thread void* tls_a;','extern __thread void* tls_a; struct TA { void* p; }; extern __thread TA tls_b; static inline void*& ga() { return tls_a; } static inline void rl(void*& q) { if (q) { TM->fe(5, q, 28); } q = 0; } static inline void rl2() { if (tls_a) { TM->fe(5, tls_a, 28); } tls_a = 0; }').replace('#define TM tls_00bdd1b0_0\n',''); x=x.replace('extern __thread Tk* tls_00bdd1b0_0;','extern __thread Tk* tls_00bdd1b0_0;\n#define TM tls_00bdd1b0_0\n'); i=x.index('void f_')
for d in ('if (tls_a) TM->fe(5, tls_a, 28); tls_a = 0;','void* q = tls_a; if (q) { TM->fe(5, q, 28); } tls_a = 0;','rl(tls_a);','rl2();','if (tls_a) { TM->fe(5, tls_a, 28); tls_a = 0; } else tls_a = 0;','if (tls_b.p) TM->fe(5, tls_b.p, 28); tls_b.p = 0;','if (ga()) TM->fe(5, ga(), 28); ga() = 0;','void** z = &tls_a; if (*z) TM->fe(5, *z, 28); *z = 0;'):
  for c in ('if (s->m_0 && s->m_64) TM->fs(s->m_0);','if (s->m_0) { if (s->m_64) TM->fs(s->m_0); }'):
    J.append((x[:i]+'void f_%s(S* s) { %s %s }\n'%(a,c,d),(c,d)))
sy='_Z10f_%sP1S'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)

J=[(j[0].replace('extern __thread void* tls_a;','extern __thread void* tls_a __attribute__((tls_model("local-exec")));'),j[1]) for j in J]
R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00c8e940'; J=[]; sy='_Z10f_%sP2Rf'%a
x=open(S+'/x9_%s.cpp'%a).read(); x=re.sub(r'extern __thread Rf\* tls_00c8e940;','extern __thread Rf* tls_00c8e940 __attribute__((tls_model("local-exec")));',x); i=x.index('void f_00')
for b in ('if (p) p->ad(); if (T) T->rl(); T = p;','if (p) p->ad(); Rf* o = T; if (o) o->rl(); T = p;','if (p) p->ad(); Rf* o = T; if (o && --o->m_8 == 0) o->v5(); T = p;','if (p) p->m_8++; if (T) { if (--T->m_8 == 0) T->v5(); } T = p;'):
  J.append((x[:i]+'void f_00c8e940(Rf* p) { %s }\n'%b,b))
R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
