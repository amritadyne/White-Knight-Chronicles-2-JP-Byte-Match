from mab import *; F.clear()
from mam import main
import itertools as it
V4='typedef __attribute__((altivec(vector__))) float V4;\nstruct M4 { V4 a, b, c, d; };\n'
for a,o in (('00b42744',2816),('00b426f8',2880)):
  Q='struct X { int a; M4* m; };\n'
  r=[]
  for ld in ('V4 x = o.a, y = o.b, z = o.c, w = o.d;','V4 x = o.a, y = o.b, w = o.d, z = o.c;'):
   for st in ('m->d = w; m->a = x; m->b = y; m->c = z;','m->a = x; m->d = w; m->b = y; m->c = z;','m->a = x; m->b = y; m->c = z; m->d = w;'):
    for pre in ('Q %s q[2676] = 1; %s q[2656] = 1;','%s q[2676] = 1; Q %s q[2656] = 1;','Q %s q[2676] = 1; %s q[2656] = 1;'):
     r.append(V4+Q+'void f(char* t, void*, X* x) { M4* m = (M4*)(t + %d); const M4& o = *x->m; %s }'%(o+720,(pre%(ld,st)).replace('Q ','char* q = t + 720; ',1).replace('Q ','')))
     r.append(r[-1].replace('q[2676] = 1','q[2676] = true').replace('char* q = t','bool* q = (bool*)t'))
  C(a,'PcPvP1X',*r)
E='struct E { char* d; u32 i; }; struct Ar { int c; int n; E* p; E* b() { return p; } E* e() { return p + n; } };\nstruct M5 { V4 a, b, c, d; M5& operator=(const M5& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; d = w; a = x; b = y; c = z; return *this; } };struct H { int x[5]; %s m; %s }; struct T { int x[2]; H* h; int z; Ar a; };\n'
C('00b661f8','P1T',*[V4+(E%q)+'void f(T* t) { Ar& A = t->a; for (E* e = A.b(), *z = A.e(); e != z; e++) { %s } }'%b for q,b in ((('M5*',''),'*(M5*)(e->d + 32) = t->h->m[e->i];'),(('u32',''),'*(M5*)(e->d + 32) = *(M5*)(e->i * 64 + t->h->m);'),(('u32',''),'*(M5*)(e->d + 32) = *(M5*)(t->h->m + e->i * 64);'),(('u32',''),'u32 k = e->i * 64; k += t->h->m; *(M5*)(e->d + 32) = *(M5*)k;'),(('M5*','M5& at(u32 i) { return m[i]; }'),'*(M5*)(e->d + 32) = t->h->at(e->i);'),(('char*',''),'*(M5*)(e->d + 32) = *(M5*)&(e->i * 64)[t->h->m];'))])
R='struct E { int k, a, b; }; struct B { char* rel(%s o) { return (char*)this + o; } }; struct T { int x[4]; %s a16; char y[28]; %s a48; u16 n; u16 z[2]; u16 d; };\n'
C('00b5dcb0','P1Ti',*[R%(ty,ty,ty)+'u32 f(T* t, int k) { %s }'%(b%p) for ty in ('int','u32') for p in ('((B*)t)->rel(t->a48) + t->a16','((B*)((B*)t)->rel(t->a48))->rel(t->a16)') for b in ('u32 n = t->n; E* e = (E*)(%s); for (u32 i = 0; i < n; i++) if (e[i].k == k) return i; return t->d;','E* e = (E*)(%s); u32 n = t->n; for (u32 i = 0; i < n; i++) if (e[i].k == k) return i; return t->d;','u32 n = t->n; E* e = (E*)(%s); for (u32 i = 0; i < n; ++i, ++e) if (e->k == k) return i; return t->d;','E* e = (E*)(%s); u32 n = t->n; for (u32 i = 0; i < n; i++) { if (e->k == k) return i; e++; } return t->d;')])
C('00b63984','P1Ti',*['struct B { char* rel(%s o) { return (char*)this + o; } }; struct T { int x[4]; %s a16; int y[5]; u32 n; %s a44; };\nu32 f(T* t, int k) { int** e = (int**)(((B*)t)->rel(t->a44) + t->a16); %s }'%(ty,ty,ty,b) for ty in ('int','u32') for b in ('for (u32 i = 0; i < t->n; i++) if (*e[i] == k) return i; return 0;','for (u32 i = 0; i < t->n; i++, e++) if (**e == k) return i; return 0;','for (u32 i = 0; i < t->n; i++) { int* q = e[i]; if (*q == k) return i; } return 0;')])
if __name__=='__main__': main()
