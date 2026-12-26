import oa3; from oa3 import *
f57=[x[1] for x in F['00ada57c'][:]]; f134=[x[1] for x in F['00adf134']]; F.clear()
F['00adf134']=[('',s+'\n// as ._Z1fP1TPKcP1NP1M 00adf134\n') for s in f134]
F['00ada57c']=[('',s.replace('extern PL pl','PL pl')) for s in f57]
AT='''#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
'''
AT2=AT.replace('u32 o, u32 n) {','u32 o, u32 n) { u32 r;').replace('if (__lwarx(p) != o)','r = __lwarx(p); if (r != o)')
AT3=AT.replace('bool cas','u32 cas').replace('{ do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }','{ u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }')
ADD=['static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (!cas(p, o, o + d)); }\n','static inline u32 add(volatile u32* p, int d) { for (;;) { u32 o = ld(p); if (cas(p, o, o + d)) return o + d; } }\n','static inline void add(volatile u32* p, int d) { u32 o, n; do { o = ld(p); n = o + d; } while (cas(p, o, n) != o); }\n']
HD_=[AT+ADD[0],AT+ADD[1],AT2+ADD[0],AT3+ADD[2],AT.replace('__lwarx(p)','(int)__lwarx(p)').replace('u32 ld','int ld').replace('u32 v = *p','int v = *p').replace('u32 o, u32 n','int o, int n')+ADD[0].replace('u32 o;','int o;')]
FE='extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }\nstruct SG { u32 z[2]; struct Al* al; u32 z2[3]; u32 fl; }; extern SG sg __asm__("lbl_SG");\nstruct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };\n'
for h in HD_:
 for tt in ('struct U { u16 a, b; };','struct U { u32 a; };'):
  hh=z+h+FE+tt
  C('00ad0b20','P1T1U',hh+'struct T { u32 z[114]; u32 n; };\nvoid f(T* t, U u) { if (likely(fn_00c5f334(t))) add(&t->n, 1); }')
  TS='struct M { u32 z[10]; }; struct T { u32 z[50]; M m; M c; u8 z2[36]; u32 on; u8 z3[40]; bool fl; u8 z4[99]; u32 n; };\n'
  for lk in ('fn_00adfe40(&t->m); %s fn_00adfd88(&t->m);','M* m = &t->m; fn_00adfe40(m); %s fn_00adfd88(m);','struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } } l(&t->m); %s'):
   C('00ad1770','P1T1U',hh+TS.replace('u8 z2[36]; u32 on; u8 z3[40]; bool fl;','u8 z2[76]; bool fl;')+'void f(T* t, U u) { if (likely(fn_00c5f334(t))) { %s } }'%(lk%'if (ld(&t->n) != 0) { add(&t->n, -1); t->fl = true; fn_00adfcd8(&t->c); }'))
   C('00ad5848','P1T1U',hh+TS.replace('u8 z2[36]; u32 on;','u32 z2[20]; u32 on;')+'void f(T* t, U u) { if (likely(fn_00c5f334(t)) && ld(&t->on) != 0) { %s } }'%(lk%'add(&t->on, -1); fn_00adfcd8(&t->c);'))
 for y in range(3):
  C('00adab14','v',z+h+FE+'struct B { u32 z[3080]; u32 p; }; extern B bb __asm__("lbl_BB"); extern volatile u32 pp __asm__("lbl_PP");\nvoid f() { %s }'%['for (;;) { u32 x = ld(&bb.p); if (x == 0) return; if (!cas(&bb.p, x, 0)) continue; fn_00ae04ec((void*)x); sg.al->v1((void*)x, 0x10440102, 0, 0); }','u32 x; while ((x = ld(&bb.p)) != 0) { if (cas(&bb.p, x, 0)) { fn_00ae04ec((void*)x); sg.al->v1((void*)x, 0x10440102, 0, 0); } }','while (u32 x = ld(&bb.p)) { if (cas(&pp, x, 0)) { fn_00ae04ec((void*)x); sg.al->v1((void*)x, 0x10440102, 0, 0); } }'][y])
hh=z+FE
s404=stf('void*','fn_00ad404c',['void*','int','void*']); s660=stf('const char*','fn_00ada660',['void*','const char*','char*'])
LK=('fn_00adfe40(&t->m); %s fn_00adfd88(&t->m);','M* m = &t->m; fn_00adfe40(m); %s fn_00adfd88(m);','{ struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } } l(&t->m); %s }')
M_='struct M { u64 z[5]; };\n'
for lk in LK:
  for r_ in ('u64 r = 0; if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { %s } return r;',):
    C('00ad81b4','P1TP1X',hh+M_+'struct T { u64 z[7]; M m; }; struct X { u64 z[25]; u64 v; };\nu64 f(T* t, X* x) { %s }'%(r_%(lk%'r = x->v;')))
  for g in ('n->nx = t->hd; t->hd = n;',):
    C('00ad20bc','P1TP1X',hh+M_+'struct X { X* nx; u32 z[51]; u32 st; }; struct T { u64 z[15]; M m; u32 z2[95]; X* hd; };\nX* f(T* t, X* n) { if (unlikely(sg.fl & 1)) fn_00ad8d6c(n); n->st = 1; %s fn_00acaa14(n, 1, 0); return n; }'%(lk%g))
  for w in ('while (t->hd) { X* x = t->hd; t->hd = x->nx; x->nx = 0; fn_00adfd88(MM); fn_00aca6b4(fn_00ad404c(t, 0, x), 0); fn_00adfe40(MM); }','X* x; while ((x = t->hd) != 0) { t->hd = x->nx; x->nx = 0; fn_00adfd88(MM); fn_00aca6b4(fn_00ad404c(t, 0, x), 0); fn_00adfe40(MM); }'):
    if 'Lk' in lk: ll=lk; mm='l.m'
    else: ll=lk; mm='m' if 'M* m' in lk else '&t->m'
    C('00ad6c34','P1T',hh+s404+M_+'struct X { u32 z[3]; X* nx; }; struct T { u64 z[2]; M m; u32 z2[129]; X* hd; };\nvoid f(T* t) { %s }'%(ll%w.replace('MM',mm)))
  for sm in ('cellFsClosedir',):
    C('00adb0f0','P1T',hh+s660+M_+'struct T { u64 z[19]; M m; int fd; u64 pos; u8 z2[282]; char nm[4]; };\nvoid f(T* t) { %s }'%(lk%('if (t->fd != -1) { char b[288]; if (unlikely(sg.fl & 16)) fn_00ad88bc(0, "%s", fn_00ada660(t, t->nm, b)); fn_01058b08(t->fd); t->fd = -1; t->pos = 0; t->nm[0] = 0; }'%sm)))
for own in ('','extern '):
 for i in ('int','u32'):
  for b in ('if ((pl.b[i / 64] >> (63 - i % 64)) & 1 && pl.e[i].a[0] == k) return &pl.e[i];','if (pl.b[i / 64] >> (63 - i % 64) & 1) if (pl.e[i].a[0] == k) return &pl.e[i];','E* e = &pl.e[i]; if ((pl.b[i / 64] >> (63 - i % 64)) & 1 && e->a[0] == k) return e;','if (tst(pl.b, i) && pl.e[i].a[0] == k) return &pl.e[i];','E* e = &pl.e[i]; if (tst(pl.b, i) && e->a[0] == k) return e;'):
    C('00ada438','j',z+'struct E { u32 a[76]; }; struct PL { u64 b[4]; E e[256]; }; %sPL pl __asm__("lbl_PL");\nstatic inline bool tst(u64* b, int i) { return (b[i / 64] >> (63 - i %% 64)) & 1; }\nE* f(u32 k) { for (%s i = 0; i < 256; i++) { %s } return 0; }'%(own,i,b))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],50); print([(x[0],x[2][-7:-4]) for x in r][:4])
