import oa4; from oa4 import *
s134=F['00adf134'][1][1]; F.clear()
DEC=['static inline void dec(volatile u32* p) { u32 o; do { o = ld(p); } while (!cas(p, o, o - 1)); }\n','static inline u32 dec(volatile u32* p) { u32 o; do { o = ld(p); } while (!cas(p, o, o - 1)); return o; }\n','static inline u32 dec(volatile u32* p) { u32 o, n; do { o = ld(p); n = o - 1; } while (!cas(p, o, n)); return n; }\n','static inline void dec(volatile int* p) { int o, n; do { o = ld((volatile u32*)p); n = o - 1; } while (!cas((volatile u32*)p, o, n)); }\n','static inline int addx(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (!cas(p, o, o + d)); return o; }\nstatic inline int dec(volatile u32* p) { return addx(p, -1); }\n','struct At { volatile u32 v; };\nstatic inline void dec(volatile u32* p) { for (;;) { u32 o = *p; __isync(); u32 n = o - 1, r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); if (r == o) break; } }\n']
OBJ=lambda h: h+'struct An { volatile u32 v; u32 g() { return ld(&v); } void d() { DD; } };\n'
for h in (AT,AT2,AT3.replace('u32 cas','u32 casx').replace('return r; }','return r; }\nstatic inline bool cas(volatile u32* p, u32 o, u32 n) { return casx(p, o, n) == o; }')):
 for d in DEC:
  pc='(volatile int*)' if 'dec(volatile int' in d else ''
  for ob in (0,1):
   hh=z+h+d+'struct An { volatile u32 v; u32 g() { return ld(&v); } void d() { dec(%s&v); } };\n'%pc+FE+'struct U { u16 a, b; };'
   TS='struct M { u32 z[10]; }; struct T { u32 z[50]; M m; M c; u8 z2[36]; An on; u8 z3[40]; bool fl; u8 z4[99]; An n; };\n'
   if ob: g1,d1='t->n.g()','t->n.d()'; g2,d2='t->on.g()','t->on.d()'; pre1=pre2=''
   else: g1,d1='a->g()','a->d()'; g2,d2=g1,d1; pre1='An* a = &t->n; '; pre2='An* a = &t->on; '
   for lk in ('fn_00adfe40(&t->m); %s fn_00adfd88(&t->m);',):
    C('00ad1770','P1T1U',hh+TS.replace('u8 z2[36]; An on; u8 z3[40]; bool fl;','u8 z2[76]; bool fl;')+'void f(T* t, U u) { if (likely(fn_00c5f334(t))) { %s } }'%(lk%('%sif (%s != 0) { %s; t->fl = true; fn_00adfcd8(&t->c); }'%(pre1,g1,d1))))
    for w in range(3):
     bb=['if (likely(fn_00c5f334(t))) { %sif (%s != 0) { %s } }','if (!likely(fn_00c5f334(t))) return; %sif (%s == 0) return; %s','if (likely(fn_00c5f334(t))) { %sif (unlikely(%s != 0)) { %s } }'][w]
     C('00ad5848','P1T1U',hh+TS.replace('u8 z2[36]; An on;','u32 z2[20]; An on;')+'void f(T* t, U u) { %s }'%(bb%(pre2,g2,lk%('%s; fn_00adfcd8(&t->c);'%d2))))
hh=z+FE
LS=['struct LX { X* hd; void push(X* n) { n->nx = hd; hd = n; } X* pop() { X* x = hd; if (x) { hd = x->nx; x->nx = 0; } return x; } };\n','static inline void push(X** h, X* n) { n->nx = *h; *h = n; }\nstatic inline X* pop(X** h) { X* x = *h; if (x) { *h = x->nx; x->nx = 0; } return x; }\nstruct LX { X* hd; };\n']
for li,l in enumerate(LS):
 for lk in LK:
  mm='l.m' if 'Lk' in lk else 'm' if 'M* m' in lk else '&t->m'
  for q in (('t->l.push(n);','LX* h = &t->l; h->push(n);','X** h = &t->l.hd; n->nx = *h; *h = n;') if li==0 else ('push(&t->l.hd, n);',)):
   for a0 in ('T* s = t; ',''):
    C('00ad20bc','P1TP1X',hh+M_+'struct X { X* nx; u32 z[51]; u32 st; };\n'+l+'struct T { u64 z[15]; M m; u32 z2[95]; LX l; };\nX* f(T* t, X* n) { %sif (unlikely(sg.fl & 1)) fn_00ad8d6c(n); n->st = 1; %s fn_00acaa14(n, 1, 0); return n; }'%(a0,lk%(q if not a0 else q.replace('t->l','s->l')))) 
  for w in ('while (X* x = %s) { fn_00adfd88(MM); fn_00aca6b4(fn_00ad404c(t, 0, x), 0); fn_00adfe40(MM); }'%('t->l.pop()' if li==0 else 'pop(&t->l.hd)'),'X** h = &t->l.hd; while (*h) { X* x = *h; *h = x->nx; x->nx = 0; fn_00adfd88(MM); fn_00aca6b4(fn_00ad404c(t, 0, x), 0); fn_00adfe40(MM); }','X** h = &t->l.hd; X* x; while ((x = *h) != 0) { *h = x->nx; x->nx = 0; fn_00adfd88(MM); fn_00aca6b4(fn_00ad404c(t, 0, x), 0); fn_00adfe40(MM); }'):
    C('00ad6c34','P1T',hh+s404+M_+'struct X { u32 z[3]; X* nx; };\n'+l+'struct T { u64 z[2]; M m; u32 z2[129]; LX l; };\nvoid f(T* t) { %s }'%(lk%w.replace('MM',mm)))
for lk in LK:
  for o in itertools.permutations(('t->fd = -1; ','t->pos = 0; ','t->nm[0] = 0; ')):
    C('00adb0f0','P1T',hh+s660+M_+'struct T { u64 z[19]; M m; int fd; u64 pos; u8 z2[282]; char nm[4]; };\nvoid f(T* t) { %s }'%(lk%('if (t->fd != -1) { char b[256]; if (unlikely(sg.fl & 16)) fn_00ad88bc(0, "cellFsClosedir", fn_00ada660(t, t->nm, b)); fn_01058b08(t->fd); %s}'%''.join(o))))
  for bb in ('if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { u64 r; %s return r; } return 0;','u64 r; if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { %s } else r = 0; return r;','if (!likely(fn_00c5f334(t)) || !likely(fn_00c5eb70(x))) return 0; u64 r; %s return r;','if (!likely(fn_00c5f334(t))) return 0; if (!likely(fn_00c5eb70(x))) return 0; u64 r; %s return r;','u64 r = 0; if (likely(fn_00c5f334(t))) { if (likely(fn_00c5eb70(x))) { %s } } return r;'):
   for et in ('bool','int'):
    C('00ad81b4','P1TP1X',hh+M_+'struct T { u64 z[7]; M m; }; struct X { u64 z[25]; u64 v; };\nu64 f(T* t, X* x) { %s }'%(bb%(lk%'r = x->v;')))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],50); print([(x[0],x[2][-7:-4]) for x in r][:4])
