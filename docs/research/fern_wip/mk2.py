import mk1; from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
c=lambda x:'(u8)(%s * 255.0f)'%x
P=[]
for un in ('union Cl { struct { float r, g, b, a; }; float f[4]; };','struct Cl { float r, g, b, a; };'):
 for e in ('G << 8 | ((A << 24 | R << 16) | B)','(A << 24 | R << 16 | B) | G << 8','A << 24 | R << 16 | B | G << 8','(R << 16 | A << 24 | B) | G << 8'):
  for w in ('void w(u32 x, u32 y) { u32 q = p; p = q + 8; ((u32*)q)[0] = x; ((u32*)q)[1] = y; }','void w(u32 x, u32 y) { u32* q = (u32*)p; p += 8; q[0] = x; q[1] = y; }'):
   for pre in ('','inl'):
    ex=e
    for l,m in zip('GARB',('k->g','k->a','k->r','k->b')): ex=ex.replace(l,c(m) if not pre else c(m.replace('k->','')))
    U=un if not pre else un.replace('float f[4]; }','float f[4]; u32 col() const { return %s; } }'%ex).replace('struct Cl { float r, g, b, a; }','struct Cl { float r, g, b, a; u32 col() const { return %s; } }'%ex)
    P.append('struct Cb { int x[2]; u32 p; %s }; struct X { int x[2]; char* q; }; %s\nvoid f(void* o, char* s, X* x) { Cl* k = (Cl*)(s + 16); ((Cb*)(x->q + 8))->w(0x41d90, %s); }'%(w,U,'k->col()' if pre else ex))
C('00b4171c','PvPcP1X',*P)
F['00b34598']=[]
for sg in (1,2):
  C('00b34598','P1T',*['%s%sstruct T { char x[1448]; char m[104]; int a, b; };\nstatic inline void h(T* t) { fn_00b33864(t->m, 1); t->b = 0; }\nvoid f(T* t) { %s }'%(mk1.ns('fn_00b34424',['T*'] if sg==1 else ['T*','int'],0).replace('extern "C"','struct T;\nextern "C"'),mk1.ns('fn_00b33864',['void*','int'],0),b.replace('ARG','t' if sg==1 else 't, 0')) for b in ('if (t->b) { h(t); return; } fn_00b34424(ARG); t->b = t->a; h(t);','if (t->b != 0) h(t); else { fn_00b34424(ARG); t->b = t->a; h(t); }')])
W=['void w(u32 x, u32 y) { u32* q = (u32*)p; p += 8; q[0] = x; q[1] = y; }','void w(u32 x, u32 y) { ((u32*)p)[0] = x; ((u32*)p)[1] = y; p += 8; }','void w(u32 x, u32 y) { u32* q = (u32*)p; p = (u32)(q + 2); q[1] = y; q[0] = x; }','void w(u32 x, u32 y) { struct Pr { u32 a, b; }; Pr* q = (Pr*)p; q->a = x; q->b = y; p += 8; }']
for w in W:
 for i in ('u32 r = v >> 3 & 1;',):
  C('00b45998','P1TP2Cbj',*['struct Cb { int x[2]; %s p; %s }; struct T { int x[7]; u32 v; };\nvoid f(T* t, Cb* c, u32 v) { if (t->v == v) return; t->v = v; %s %s c->w(0x40324, r); }'%(ty,w if ty=='u32' else w.replace('p += 8','p += 2').replace('(u32)(q + 2)','q + 2'),i,' '.join(o)) for ty in ('u32','u32*') for o in (mk1.B7[::-1],mk1.B7)])
C('00b5d9c0','P1TP1D',*['extern "C" int fn_01058cc8(void*, void*);\nstruct T { int x[4]; int a16; int y[7]; int a48, a52, a56, a60; int z; T* self; int a72; }; struct D { u32 a; int b; u32 c; int d; };\nvoid f(T* t, D* d) { if (t->self != t) { t->self = t; fn_01058cc8(t, &t->a72); } %s }'%b for b in ('int b = t->a16; d->a = b + t->a72 + t->a48; d->b = t->a52; d->c = b + (u32)t + t->a56; d->d = t->a60;','int b = t->a16; d->a = b + t->a72 + t->a48; d->b = t->a52; char* q = (char*)t + b; d->c = (u32)(q + t->a56); d->d = t->a60;','int b = t->a16; char* q = (char*)t + b; d->a = b + t->a72 + t->a48; d->b = t->a52; d->c = (u32)(q + t->a56); d->d = t->a60;')])
C('00b5d9c0','P1TPj',*['extern "C" int fn_01058cc8(void*, void*);\nstruct T { int x[4]; u32 a16; int y[7]; u32 a48, a52, a56, a60; int z; T* self; u32 a72; };\nvoid f(T* t, u32* d) { if (t->self != t) { t->self = t; fn_01058cc8(t, &t->a72); } %s }'%b for b in ('d[0] = t->a16 + t->a72 + t->a48; d[1] = t->a52; d[2] = (u32)t + t->a16 + t->a56; d[3] = t->a60;','u32 b = t->a16; d[0] = b + t->a72 + t->a48; d[1] = t->a52; d[2] = b + (u32)t + t->a56; d[3] = t->a60;')])
for a,k,m in (('00b23834',8,5),('00b23960',3,2)):
 C(a,'P1T',*['struct I { int x[3]; int k; int y[9]; u32 id; }; struct G { int x[5]; u32 n; I** p; }; struct T { int x[7]; u32 n; G** p; int y; u32 c[%d]; void a(u32 i) { %s } };\nvoid f(T* t) { %s }'%(m,q.replace('MM',str(m)),b.replace('KK',str(k))) for q in ('if (i < MM) (*(u32*)((u32)this + i * 4 + 40))++;','u32* z = &c[i]; if (i < MM) ++*z;','struct Z { u32 x[10]; u32 c; }; Z* z = (Z*)((char*)this + i * 4); if (i < MM) z->c++;','if (i < MM) { struct Z { u32 x[10]; u32 c; }; Z* z = (Z*)((u32*)this + i); z->c++; }') for b in ('for (u32 i = 0; i != t->n; i++) { G* g = t->p[i]; for (u32 j = 0; j != g->n; j++) { I* q = g->p[j]; if (q->k == KK) t->a(q->id); } }','u32 n = t->n; G** p = t->p; for (u32 i = 0; i != n; i++, p++) { G* g = *p; for (u32 j = 0; j < g->n; j++) { I* q = g->p[j]; if (q->k == KK) t->a(q->id); } }')])
CPP='extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\nstruct V { char* p; %s n; };\nstatic inline void cp(const V& s, V& d, u32 z) { %s }\nstruct T { int x[5]; V a; int y[2]; V b; V c; V d; };\nvoid f(T* t) { %s }'
C('00b65ed8','P1T',*[CPP%(ty,g,b) for ty in ('u32','int') for g in ('if (d.n == s.n) fn_00bc8580(d.p, s.p, d.n * z);','if (s.n != d.n) return; fn_00bc8580(d.p, s.p, d.n * z);','u32 m = d.n * z; if (d.n == s.n) fn_00bc8580(d.p, s.p, m);') for b in ('cp(t->a, t->c, 64); cp(t->b, t->d, 16);',)])
MM='extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\nstruct V3 { __attribute__((altivec(vector__))) float a, b, c; }; struct V { V3* d; %s n; }; struct T { int x[4]; V a, b; };\n'
C('00b64a38','P1T',*[MM%ty+'static inline void cp(const V& s, V& d) { if (d.n == s.n) fn_00bc8580(d.d, s.d, %s); }\nvoid f(T* t) { cp(t->a, t->b); }'%z for ty in ('u32','int') for z in ('(d.n * 48) & ~15','d.n * sizeof(V3)','(d.n * 64 - d.n * 16) & ~15')])
if __name__=='__main__': main()
