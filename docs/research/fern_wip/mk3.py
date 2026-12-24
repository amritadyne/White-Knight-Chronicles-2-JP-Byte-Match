import mk2; from mab import *
from mk2 import mk1, MM, CPP, c
F.clear()
from mam import main
import itertools as it
P=[]
U0='union Cl { struct { float r, g, b, a; }; float f[4]; };'
for ty in ('u8','u32'):
 for o in (('g','a','r','b'),('b','r','a','g')):
  for e in ('a << 24 | r << 16 | g << 8 | b','(a << 24 | r << 16 | b) | g << 8','g << 8 | (a << 24 | r << 16 | b)'):
   for w in ('void w(u32 x, u32 y) { u32 q = p; p = q + 8; ((u32*)q)[0] = x; ((u32*)q)[1] = y; }','void w(u32 x, u32 y) { u32 q = p; p = q + 8; ((u32*)q)[1] = y; ((u32*)q)[0] = x; }'):
    for ord_ in (0,1):
     L=' '.join('%s %s = %s;'%(ty,z,c('k->'+z)) for z in o)
     B='Cb* cb = (Cb*)(x->q + 8); '
     P.append('struct Cb { int x[2]; u32 p; %s }; struct X { int x[2]; char* q; }; %s\nvoid f(void* o, char* s, X* x) { Cl* k = (Cl*)(s + 16); %s }'%(w,U0,(B+L if ord_ else L+B)+' cb->w(0x41d90, %s);'%e))
for e in it.permutations(('G << 8','A << 24','R << 16','B')):
  ex=' | '.join(e)
  for l,m in zip('GARB',('k->g','k->a','k->r','k->b')): ex=ex.replace(l,c(m))
  P.append('struct Cb { int x[2]; u32 p; void w(u32 x, u32 y) { u32 q = p; p = q + 8; ((u32*)q)[0] = x; ((u32*)q)[1] = y; } }; struct X { int x[2]; char* q; }; %s\nvoid f(void* o, char* s, X* x) { Cl* k = (Cl*)(s + 16); ((Cb*)(x->q + 8))->w(0x41d90, %s); }'%(U0,ex))
C('00b4171c','PvPcP1X',*P)
C('00b5d9c0','P1TP1D',*['extern "C" int fn_01058cc8(void*, void*);\nstruct T { int x[4]; int a16; int y[7]; int a48, a52, a56, a60; int z; T* self; int a72; char* rel(int o) { return (char*)this + o; } }; struct D { u32 a; int b; u32 c; int d; };\nvoid f(T* t, D* d) { if (t->self != t) { t->self = t; fn_01058cc8(t, &t->a72); } %s }'%b for b in ('int b = t->a16; d->a = b + t->a72 + t->a48; d->b = t->a52; d->c = (u32)(t->rel(b) + t->a56); d->d = t->a60;','int b = t->a16; d->a = b + t->a72 + t->a48; d->b = t->a52; d->c = (u32)&((char*)t)[b] + t->a56; d->d = t->a60;','u32 b = t->a16; d->a = b + t->a72 + t->a48; d->b = t->a52; b += (u32)t; d->c = b + t->a56; d->d = t->a60;')])
for a,k,m in (('00b23834',8,5),('00b23960',3,2)):
 C(a,'P1T',*['struct I { int x[3]; int k; int y[9]; u32 id; }; struct G { int x[5]; u32 n; I** p; }; struct T { int x[7]; u32 n; G** p; int y; u32 c[%d]; };\nvoid f(T* t) { %s }'%(m,b.replace('KK',str(k)).replace('ADD',q.replace('MM',str(m)))) for q in ('u32 i = q->id; u32* z = (u32*)(i * 4 + (u32)t + 40); if (i < MM) ++*z;','u32 i = q->id; if (i < MM) (*(u32*)(i * 4 + (u32)t + 40))++;','u32 i = q->id; if (i < MM) t->c[i]++;','u32 i = q->id; u32* z = &t->c[i]; if (i < MM) ++*z;','u32 i = q->id; u32* z = t->c; if (i < MM) z[i]++;') for b in ('u32 n = t->n; G** p = t->p; for (u32 i = 0; i != n; i++, p++) { G* g = *p; for (u32 j = 0; j < g->n; j++) { I* q = g->p[j]; if (q->k == KK) { ADD } } }','for (u32 i = 0; i != t->n; i++) { G* g = t->p[i]; for (u32 j = 0; j < g->n; j++) { I* q = g->p[j]; if (q->k == KK) { ADD } } }')])
C('00b65ed8','P1T',*[(CPP%(ty,g,b)) for ty in ('u32',) for g in ('if (d.n == s.n) fn_00bc8580(d.p, s.p, d.n * z);','if (s.n != d.n) return; fn_00bc8580(d.p, s.p, d.n * z);') for b in ('V& d = t->c; V& s = t->a; cp(s, d, 64); V& d2 = t->d; V& s2 = t->b; cp(s2, d2, 16);','const V& s = t->a; V& d = t->c; cp(s, d, 64); const V& s2 = t->b; V& d2 = t->d; cp(s2, d2, 16);')])
for z in ('(d.n * 48) & ~15','d.n * sizeof(V3)'):
 C('00b64a38','P1T',*[MM%'u32'+'static inline void cp(%s) { if (d.n == s.n) fn_00bc8580(d.d, s.d, %s); }\nvoid f(T* t) { %s }'%(sg,z,b) for sg,b in (('const V& s, V& d','V& d = t->b; V& s = t->a; cp(s, d);'),('V& d, const V& s','V& s = t->a; V& d = t->b; cp(d, s);'),('V& d, V s','cp(t->b, t->a);'),('V d, V s','cp(t->b, t->a);'))]+[MM%'u32'+'struct W { V v; W& operator=(const W& o) { if (v.n == o.v.n) fn_00bc8580(v.d, o.v.d, %s); return *this; } }; struct T2 { int x[4]; W a, b; };\nvoid f(T* t) { T2* q = (T2*)t; q->b = q->a; }'%z.replace('d.n','v.n')])
if __name__=='__main__': main()
