from mab import *; F.clear()
from mam import main
import itertools as it
V4='typedef __attribute__((altivec(vector__))) float V4;\n'
for a,o in (('00b42744',2816),('00b426f8',2880)):
  r=[]
  for m4 in ('struct M4 { V4 a, b, c, d; };','struct M4 { V4 a, b, c, d; M4& operator=(const M4& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; a = x; b = y; c = z; d = w; return *this; } };','struct M4 { V4 a, b, c, d; M4& operator=(const M4& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };','struct M4 { V4 a, b, c, d; M4& operator=(const M4& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; d = w; a = x; b = y; c = z; return *this; } };'):
   Q='struct Q { char x[1936]; bool b1; char y[719]; bool b2; char z[19]; bool b3; char w[%d]; M4 m; }; struct T { char x[720]; Q q; }; struct X { int a; M4* m; };\n'%(o-2677)
   for b in ('t->q.m = *x->m; t->q.b3 = true; t->q.b2 = true;','t->q.b3 = true; t->q.m = *x->m; t->q.b2 = true;','t->q.m = *x->m; t->q.b2 = true; t->q.b3 = true;','Q* q = &t->q; M4* m = (M4*)((char*)t + %d); *m = *x->m; q->b3 = true; q->b2 = true;'%(o+720),'Q* q = &t->q; M4* m = (M4*)((char*)t + %d); q->b3 = true; *m = *x->m; q->b2 = true;'%(o+720)):
     r.append(V4+m4+Q+'void f(T* t, void*, X* x) { %s }'%b)
  C(a,'P1TPvP1X',*r)
E='struct E { char* d; u32 i; }; struct Ar { int c; int n; E* p; E* b() { return p; } E* e() { return p + n; } };\nstruct H { int x[5]; char* m; }; struct T { int x[2]; H* h; int z; Ar a; };\n'
C('00b661f8','P1T',*[V4+m4+E+'void f(T* t) { Ar& A = t->a; for (E* e = A.b(), *z = A.e(); e != z; e++) *(M4*)(e->d + 32) = *(M4*)(t->h->m + e->i * 64); }' for m4 in ('struct M4 { V4 a, b, c, d; M4& operator=(const M4& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; a = x; b = y; c = z; d = w; return *this; } };','struct M4 { V4 a, b, c, d; M4& operator=(const M4& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; d = w; a = x; b = y; c = z; return *this; } };','struct M4 { V4 a, b, c, d; M4& operator=(const M4& o) { d = o.d; a = o.a; b = o.b; c = o.c; return *this; } };','struct V { V4 v; V& operator=(const V& o) { v = o.v; return *this; } }; struct M4 { V a, b, c, d; };')])
# this+off order
for ad in ('00b5dcb0',):
  C(ad,'P1Ti',*['struct E { int k, a, b; }; struct B { char* rel(%s o) { return (char*)this + o; } }; struct T { int x[4]; %s a16; char y[28]; %s a48; u16 n; u16 z[2]; u16 d; };\nu32 f(T* t, int k) { E* e = (E*)(%s); for (u32 i = 0; i < t->n; i++) if (e[i].k == k) return i; return t->d; }'%(ty,ty,ty,p) for ty in ('int','u32') for p in ('((B*)t)->rel(t->a48) + t->a16','((B*)((B*)t)->rel(t->a48))->rel(t->a16)','&((char*)t)[t->a48] + t->a16','(char*)((int*)t + t->a48 / 4) + t->a16')])
if __name__=='__main__': main()
