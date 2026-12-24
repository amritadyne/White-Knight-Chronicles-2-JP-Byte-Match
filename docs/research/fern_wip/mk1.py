from mab import *; F.clear()
from mam import main
import itertools as it
def ns(nm,args,asmr): return 'extern "C" { static __attribute__((noinline)) int %s(%s) { __asm__ volatile ("" : : %s : "memory"); return 0; } }\n'%(nm,', '.join('%s a%d'%(t,i) for i,t in enumerate(args)),', '.join('"r"(a%d)'%i for i in range(len(args))))
SF='.0f'
cv=lambda x:'(u8)(u32)(%s * 255.0f)'%x
cs=[lambda x:'(u8)(int)(%s * 255.0f)'%x,lambda x:'(u8)(%s * 255.0f)'%x,lambda x:'((u32)(int)(%s * 255.0f) & 255)'%x]
P=[]
for c in cs:
 for e in ('%s << 24 | %s << 16 | %s << 8 | %s','(%s << 24 | %s << 16) | (%s << 8 | %s)'):
  P.append('extern "C" int fn_00b7a418(u32, u32, int, u32);\nstruct T { int a; u32 h; };\nvoid f(T* t, u32 id, float r, float g, float b, float a) { fn_00b7a418(t->h, id, 15, %s); }'%(e%(c('a'),c('r'),c('g'),c('b'))))
C('00b56570','P1Tjffff',*P)
P=[]
for c in cs:
 for e in ('%s << 24 | %s << 16 | %s << 8 | %s','(%s << 24 | %s << 16) | (%s << 8 | %s)'):
  for w in ('void w(u32 x, u32 y) { u32 q = p; p = q + 8; ((u32*)q)[0] = x; ((u32*)q)[1] = y; }','void w(u32 x, u32 y) { u32 q = p; p = q + 8; ((u32*)q)[1] = y; ((u32*)q)[0] = x; }'):
   P.append('struct Cb { int x[2]; u32 p; %s }; struct X { int x[2]; char* q; }; struct Cl { float r, g, b, a; };\nvoid f(void* o, char* s, X* x) { Cl* k = (Cl*)(s + 16); ((Cb*)(x->q + 8))->w(0x41d90, %s); }'%(w,e%(c('k->a'),c('k->r'),c('k->g'),c('k->b'))))
C('00b4171c','PvPcP1X',*P)
C('00b3990c','P1T',*[('%sstruct T { u8 a, b; bool c; u8 d; u32 h; int y; void* p; u32 n; };\nvoid f(T* t) { %s }'%(ns('fn_00b3970c',['u32','void*','u32'],0),b)) for b in ('if (!(t->c && t->p)) %s fn_00b3970c(t->h + 8, t->p, t->n); t->c = false; t->p = 0;'%TRAP,'if (!t->c || t->p == 0) %s fn_00b3970c(t->h + 8, t->p, t->n); t->p = 0; t->c = false;'%TRAP)])
for a1 in ('int',):
 C('00b34598','P1T',*['%s%sstruct T { char x[1448]; char m[104]; int a, b; };\nvoid f(T* t) { %s }'%(ns('fn_00b34424',['T*'],0).replace('extern "C"','struct T;\nextern "C"') if sg==1 else ns('fn_00b34424',['T*','int'],0).replace('extern "C"','struct T;\nextern "C"'),ns('fn_00b33864',['void*','int'],0),b.replace('ARG','t' if sg==1 else 't, 0')) for sg in (1,2) for b in ('if (t->b == 0) { fn_00b34424(ARG); t->b = t->a; } fn_00b33864(t->m, 1); t->b = 0;',)])
B7=['if (v & 1) r |= 0x1000000;','if (v & 2) r |= 0x10000;','if (v & 4) r |= 0x100;']
C('00b45998','P1TP2Cbj',*['struct Cb { int x[2]; u32 p; void w(u32 x, u32 y) { u32 q = p; p = q + 8; %s } }; struct T { int x[7]; u32 v; };\nvoid f(T* t, Cb* c, u32 v) { if (t->v == v) return; t->v = v; %s %s c->w(0x40324, r); }'%(w,i,' '.join(o)) for w in ('((u32*)q)[0] = x; ((u32*)q)[1] = y;','((u32*)q)[1] = y; ((u32*)q)[0] = x;') for i in ('u32 r = v >> 3 & 1;','u32 r = (v & 8) != 0;') for o in (B7[::-1],B7)])
C('00b5d9c0','P1TP1D',*['extern "C" int fn_01058cc8(void*, void*);\nstruct T { int x[4]; int a16; int y[7]; int a48, a52, a56, a60; int z; %s self; int a72; }; struct D { u32 a; int b; u32 c; int d; };\nvoid f(T* t, D* d) { %s }'%(ty,b) for ty,c1 in (('T*','t'),) for b in ('if (t->self != t) { t->self = t; fn_01058cc8(t, &t->a72); } d->a = t->a16 + t->a72 + t->a48; d->b = t->a52; d->c = (u32)t + t->a16 + t->a56; d->d = t->a60;','if (t->self != t) { t->self = t; fn_01058cc8(t, &t->a72); } d->a = t->a16 + t->a72 + t->a48; d->b = t->a52; d->c = t->a16 + (u32)t + t->a56; d->d = t->a60;')])
for a,k,m in (('00b23834',8,5),('00b23960',3,2)):
 C(a,'P1T',*['struct I { int x[3]; int k; int y[9]; u32 id; }; struct G { int x[5]; u32 n; I** p; }; struct T { int x[7]; u32 n; G** p; int y; int c[%d]; void a(u32 i) { if (i < %d) c[i]++; } };\nvoid f(T* t) { %s }'%(m,m,b.replace('KK',str(k))) for b in ('for (u32 i = 0; i < t->n; i++) { G* g = t->p[i]; for (u32 j = 0; j < g->n; j++) { I* q = g->p[j]; if (q->k == KK) t->a(q->id); } }','for (u32 i = 0; i < t->n; i++) for (u32 j = 0; j < t->p[i]->n; j++) if (t->p[i]->p[j]->k == KK) t->a(t->p[i]->p[j]->id);')])
F['00b23834']=[(k,s) for k,s in F['00b23834']]
CPP='extern "C" void* fn_00bc8580(void*, const void*, u32) throw();\nstruct V { char* p; %s n; };\nstatic inline void cp(V& d, const V& s, u32 z) { %s }\nstruct T { int x[5]; V a; int y[2]; V b; V c; V d; };\nvoid f(T* t) { %s }'
C('00b65ed8','P1T',*[CPP%(ty,g,b) for ty in ('u32','int') for g in ('if (d.n == s.n) fn_00bc8580(d.p, s.p, d.n * z);','if (s.n != d.n) return; fn_00bc8580(d.p, s.p, d.n * z);','u32 m = d.n * z; if (d.n == s.n) fn_00bc8580(d.p, s.p, m);') for b in ('cp(t->c, t->a, 64); cp(t->d, t->b, 16);',)])
FC='extern "C" int fn_00b7a418(u32, u32, int, u32);\nstruct T { int a; u32 h; };\n'
if __name__=='__main__': main()
