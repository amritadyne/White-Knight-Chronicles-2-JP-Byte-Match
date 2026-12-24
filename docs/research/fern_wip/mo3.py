import mo2; from mo2 import SC,CO,SI,PN,RG,AS,FL,HD,gg,FD
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
C('00b2429c','PciPP2Ix',*[FD%(g,b) for g in gg for b in ('if (d->ty == 1) { d->u = fn_00bcd260(s); d->v = fn_00bcd260(s + 8); return 1; } if (d->ty == 2) { fn_00bcdc80(er); return 0; } return 0;','int r = 0; if (d->ty == 1) { d->u = fn_00bcd260(s); d->v = fn_00bcd260(s + 8); r = 1; } else if (d->ty == 2) { fn_00bcdc80(er); r = 0; } return r;','switch (d->ty) { case 1: d->u = fn_00bcd260(s); d->v = fn_00bcd260(s + 8); return 1; case 2: fn_00bcdc80(er); return 0; } return 0;')])
C('00b76a1c','P1TS0_',*[CO+'extern "C" int fn_00bc8580(void*, void*, u32); extern "C" void* fn_00c6d290(void*, int);\nstruct R { u32 b, e, c; %s }; struct T { int x[5]; R* r; %s };\nvoid f(T* t, T* s) { %s }'%(m,m2,b.replace('ASR',AS+' for (;;) { }')) for m,m2 in (('u32 sz() { return e - b; } u32 us() { return c - b; }','u32 sz() { return r->sz(); } u32 us() { return r->us(); } void* p() { return (void*)r->b; }'),) for b in ('u32 n = s->r->c - s->r->b; if (t->r->e - t->r->b < n) { ASR } fn_00bc8580((void*)t->r->b, (void*)s->r->b, n);','if (t->sz() < s->us()) { ASR } fn_00bc8580(t->p(), s->p(), s->us());','u32 n = s->us(); if (t->sz() < n) { ASR } fn_00bc8580(t->p(), s->p(), n);','if (!(t->sz() >= s->us())) { ASR } fn_00bc8580(t->p(), s->p(), s->us());','R* a = s->r; R* b = t->r; if (b->e - b->b < a->c - a->b) { ASR } fn_00bc8580((void*)b->b, (void*)a->b, a->c - a->b);','R* a = s->r; R* b = t->r; if (b->sz() < a->us()) { ASR } fn_00bc8580((void*)b->b, (void*)a->b, a->us());')])
P=[]
B0=[s for k,s in O['00b59ccc']]
for s in B0:
 if '(u32 i' in s:
  P.append(s)
  i=s.index('u32 s[8][32];'); 
  h=s.index('H* h = t->h;') if 'H* h = t->h;' in s else s.index('for (u32')
  body=s[h:s.rindex('}')]
  P.append(s[:h].replace('u32 s[8][32]; };','u32 s[8][32]; }; static inline void ap(T* t) { %s }'%body)+'ap(t); }')
  P.append(s[:h].replace('u32 s[8][32]; };','u32 s[8][32]; void ap() { %s } };'%body.replace('t->',''))+'t->ap(); }')
  P.append(s[:h].replace('u32 s[8][32]; };','u32 s[8][32]; }; static inline void ap(H* h, u32* p) { for (u32 i = 0; i < 32; i++) fn_00b79c10(h, i, p[i]); fn_00b82fa0(h->p + 24); }')+'ap(t->h, t->s[t->n]); }')
C('00b59ccc','P1T',*P)
SC5='typedef unsigned long long u64;\nstatic inline int spi(u32 a, u32 b) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 p3 __asm__("5"); register u64 p4 __asm__("6"); register u64 p5 __asm__("7"); register u64 p6 __asm__("8"); register u64 p7 __asm__("9"); register u64 p8 __asm__("10"); register u64 n __asm__("11") = 169; __asm__ volatile ("sc" : "=r"(n), "=r"(p1), "=r"(p2), "=r"(p3), "=r"(p4), "=r"(p5), "=r"(p6), "=r"(p7), "=r"(p8) : "r"(p1), "r"(p2), "r"(n) : "r0", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)p1; }\n'
F['00b31258']=[(k+a+c,s.replace(SC,SC5.replace('u32 a, u32 b',a+' a, '+a+' b')).replace('sc4((u16)a, (u16)b, 169)',c)) for k,s in O['00b31258'] for a in ('u32','u16') for c in ('spi((u16)a, (u16)b)','spi(a, b)')]
F['00b31258']+=[(k+'g',s.replace('int f(','void f(').replace('if (r == 0) {','if (r) { fn_00bcc1d0("sys_spu_initialize(%d, %d) failed : %d\\n", a, b, r); return; } {').replace('} else fn_00bcc1d0("sys_spu_initialize(%d, %d) failed : %d\\n", a, b, r);','}')) for k,s in F['00b31258']]
F['00b33ab4']=[(k+str(i),s.replace('u32 v; int y; u8 b;',x)) for k,s in O['00b33ab4'][:1] for i,x in enumerate(('int v; int y; u8 b;','volatile u32 v; int y; u8 b;','volatile u32 v; int y; volatile u8 b;'))]
F['00b33ab4']+=[(k+'p',s.replace('u32 v; int y; u8 b;','void* v; int y; u8 b;').replace('u32 v = e->v','void* v = e->v').replace('u32 r = 0','void* r = 0').replace('return r','return (u32)r')) for k,s in O['00b33ab4'][:1]]
C('00b25fc0','P1Tjh',*[ 'struct I { u32 n; u32 off; }; struct E { u8 b; int x[4]; };\nstruct Rl { u32 h; int o; }; extern "C" u32 fn_00b2efcc(Rl*);\nstruct T { int x[2]; Rl r; };\n%s\nvoid f(T* t, u32 i, u8 v) { %s }'%(h,b) for h,b in (('static inline void st(Rl* r, u32 i, %s v) { u32 p = fn_00b2efcc(r); I* q = (I*)(p + r->o); if (i < q->n) ((E*)(p + q->off))[i].b = v; }'%x,'st(&t->r, i, %s);'%y) for x in ('u8','bool','u32','int') for y in ('v','(u8)v','v != 0'))]+['struct I { u32 n; u32 off; }; struct E { u8 b; int x[4]; };\nstruct Rl { u32 h; int o; }; extern "C" u32 fn_00b2efcc(Rl*);\nstruct T { int x[2]; Rl r; };\nvoid f(T* t, u32 i, u8 v) { Rl* r = &t->r; u32 p = fn_00b2efcc(r); u32 a = p + r->o; I* q = (I*)a; if (q->n <= i) return; u32 c = v; u32 k = i * 20; u32 z = k + (p + q->off); *(u8*)z = c; }'])
if __name__=='__main__': main()
