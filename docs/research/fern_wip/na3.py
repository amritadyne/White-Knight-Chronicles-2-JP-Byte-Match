import sys
import na1; from na1 import *
F.clear()
from mam import main
from hc import hc
KN='struct Ky { u32 n; void* p; };\nstruct N { u32 a, b; Ky k; };\nstruct V { u32 c; NT n; N** p; };\nstruct O { u32 z[4]; V v; };\n'
P=[]
for ne in ('a->n != b->n','b->n != a->n'):
 for w in ('a','b'):
  for cc in ('eq(k, &(*p)->k)','eq(&(*p)->k, k)'):
   for xy in ('x, y','y, x'):
    for ab in (('a','b'),('b','a')):
     for lp in ('N** p = v->p; for (NT i = 0; i < v->n; i++, p++) if (EQ) return i; return -1;',):
      for rt in ('int','u32'):
       e='static inline bool e8(const u8* x, const u8* y, u32 n) { %s }\nstatic inline bool e64(const u64* x, const u64* y, u32 n) { %s }\n'%(L8,L8)
       e+='static inline bool eq(const Ky* a, const Ky* b) { if (%s) return false; u32 r = %s->n & 7; u32 m = %s->n >> 3; const u8* x = (const u8*)a->p + m * 8; const u8* y = (const u8*)b->p + m * 8; return e8(%s, r) && e64((const u64*)%s->p, (const u64*)%s->p, m); }\n'%(ne,w,w,xy,ab[0],ab[1])
       P.append((SA+KN+e+'static inline RT fnd(V* v, const Ky* k) { %s }\nRT f(O* o, const Ky* k) { return fnd(&o->v, k); }'%lp.replace('EQ',cc)).replace('RT',rt).replace('NT','u32'))
C('00b0af38','P1OPK2Ky',*P)
if __name__=='__main__':
  if len(sys.argv)<2 or sys.argv[1][0]=='0': main()
  else:
    ch='switch (ty) { case 1: t->a = 12; t->b = ty; break; case 3: %s break; case 7: %s break; }'%(A[3],A[7])
    hc('00aff8e4','._Z1fP1Tjjj',SA+MS+'void f(T* t, u32 ty, u32 n, u32 v) { if (n > 8) TRAP; @@ '+ch+' fn_00bc80a0(t->data, 0, t->a * t->n); }',['t->ty = ty;','t->n = n;','t->v = v;','t->a = 0;','t->c = 0;','t->d = 0;','t->e = 0;'],6)
