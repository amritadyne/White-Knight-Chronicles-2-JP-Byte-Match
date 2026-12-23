import g3; from g3 import *
from chain import *
import sys; AR=g1.AR; R=g2.R
L=[]
P5=[p for p in g2.P if 'bool at(const T& x) { if (n >= cap) return false' in p][0]
ATS=['if (n < cap) { T* q = d + n; if (q) *q = x; n++; return true; } return false;','if (n >= cap) return false; T* q = d + n; if (q) { *q = x; n++; } return true;','if (n >= cap) return false; T* q = d + n; if (!q) return false; new (q) T(x); n++; return true;','if (n >= cap) return false; if (d + n) { new (d + n) T(x); ++n; } return true;','if (n >= cap) return false; T* q = d + n; if (q) { new (q) T(x); ++n; } return true;']
ES=['struct E { void* a; void* b; void* c; };','struct E { void* a; void* b; void* c; E(const E& o) : a(o.a), b(o.b), c(o.c) {} };','struct E { int a; int b; int c; };','struct E { void* a; int b; void* c; };']
for i,a in enumerate(ATS):
  for j,e in enumerate(ES):
    if 'E(const' not in e or 'new' in a:
      p='bool at(const T& x) { '+a+' } void push(const T& x) { if (!at(x)) { rsv(n + 4); at(x); } }'
      L.append(('a%de%d'%(i,j),W+PLN+AR(R[0],p)+e+'\nvoid f(Ar<E>* t, const E& e) { t->push(e); }\n// as ._Z1fP2ArI1EERKS0_ 00c7a838\n'))
if __name__=='__main__':
    flags(['-O3','-fno-sched-interblock']); go('00c7a838',L,8,50)
