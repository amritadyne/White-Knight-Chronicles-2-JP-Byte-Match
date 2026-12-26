from pk1 import *
import pclimb
F.clear()
E=open(S+'/hkok/00acf3b0.cpp').read(); AT=E[E.index('#include <ppu_int'):E.index('struct T {')]
# 00acc974 op retry over overlays
a='00ad4fac'
h=AT+'struct M { u64 z[5]; };\nstruct Op { Op* nx; }; struct T { u8 z[56]; M m56; u8 z1[24]; M m120; u8 z2[364]; volatile u32 fr; Op* a; Op* b; Op* c; Op* d; };\ntypedef void (*Fn)(void*, Op*);\nextern "C" bool fn_00c5f334(T*); extern "C" bool fn_00c5eb70(Op*); extern "C" void fn_00adfe40(M*); extern "C" void fn_00adfd88(M*);\n'
h+='static inline Op* tk(volatile u32* p) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, 0))); return (Op*)o; }\n@W'
H4=h
PB=['static inline void pb(volatile u32* p, Op* l) { while (@U(!cas(p, 0, (u32)l))) { Op* n = tk(p); @T } }\n']
TL=['if (@V(l != 0)) { Op** q = &n; while (*q) q = &(*q)->nx; *q = l; } l = n;','if (@V(l == 0)) l = n; else { Op** q = &n; while (*q) q = &(*q)->nx; *q = l; l = n; }','app(&n, l); l = n;','apq(n, l);']
AP='static inline void app(Op** q, Op* l) { if (@V(l == 0)) return; while (*q) q = &(*q)->nx; *q = l; }\nstatic inline void apq(Op*& n, Op*& l) { if (@V(l != 0)) { Op** q = &n; while (*q) q = &(*q)->nx; *q = l; } l = n; }\n'
LP=['static inline void ea(Op* o, Fn f, void* c) { while (o) { fn_00c5eb70(o); f(c, o); o = o->nx; } }\n','static inline void ea(Op* o, Fn f, void* c) { for (; o != 0; o = o->nx) { fn_00c5eb70(o); f(c, o); } }\n']
for t in TL:
  for l in LP:
    for u in ('unlikely',''):
      for v in ('unlikely','likely',''):
        w=AP+PB[0].replace('@T',t)+l
        w=w.replace('@U',u).replace('@V',v)
        for m in ('Op* l = tk(&t->fr); ea(l, fn, c); if (@Y(l != 0)) pb(&t->fr, l);','Op* l = tk(&t->fr); if (l) { ea(l, fn, c); pb(&t->fr, l); }','Op* l = tk(&t->fr); ea(l, fn, c); if (!(l == 0)) pb(&t->fr, l);'):
          add(a,H4.replace('@W',w)+'void f(T* t, Fn fn, void* c) { if (unlikely(!fn_00c5f334(t))) return; fn_00adfe40(&t->m56); fn_00adfe40(&t->m120); %s ea(t->a, fn, c); ea(t->b, fn, c); ea(t->c, fn, c); ea(t->d, fn, c); fn_00adfd88(&t->m120); fn_00adfd88(&t->m56); }'%m.replace('@Y','likely'))
if __name__=='__main__': run(3000)
