import od3; from od3 import *
F.clear()
TT='''struct T { u32 z[14]; M a; u32 z2[26]; M b; M c; u8 z3[76]; bool fl; u8 z4[127]; u32 n;
 void sig() { fn_00adfe40(&b); fl = true; fn_00adfcd8(&c); fn_00adfd88(&b); }
 void done(In* p) { fn_00c5f334(this); add(&n, 1); fn_00adfe40(&a); p->q->b; p->t1 = tb(); sig(); fn_00adfd88(&a); } };
static inline void st(In* p) { p->t0 = tb(); if (unlikely(sg.fl & 1)) fn_00ad9340(p->op); }
'''
O='fn_00c5eb70(p->op); '
B=['int r = 0x80010707; if (E) { %sif (ev == 2) st(p); else t->done(p); r = 0; } return r;'%O,'int r = 0x80010707; if (E) { %sif (ev == 2) { st(p); r = 0; } else { t->done(p); r = 0; } } return r;'%O,'if (!(E)) return 0x80010707; %sif (ev == 2) st(p); else t->done(p); return 0;'%O,'int r = 0; if (E) { %sif (ev == 2) st(p); else t->done(p); } else r = 0x80010707; return r;'%O,'int r = 0x80010707; switch (ev) { case 2: case 3: %sif (ev == 2) st(p); else t->done(p); r = 0; } return r;'%O]
for b in B:
 for e in ('ev == 2 || ev == 3','(u8)(ev - 2) <= 1','ev > 1 && ev < 4'):
  for ty in ('u8','s8','char'):
   for w in range(4):
     bb=b.replace('E',e) 
     bb=b.replace('(E)','(%s)'%e)
     if w==0: g='static inline int g(T* t, %s ev, In* p) { %s }\nint f(T* t, u32, %s ev, In* p) { return g(t, ev, p); }'%(ty,bb,ty)
     elif w==1: g='int f(T* t, u32, %s e0, In* p) { %s ev = e0; %s }'%(ty,ty,bb)
     elif w==2: g='int f(T* t, u32, %s e0, In* p) { int ev = e0; %s }'%(ty,bb)
     else: g='enum Ev { E0, E1, E2, E3 };\nint f(T* t, u32, %s e0, In* p) { Ev ev = (Ev)e0; %s }'%(ty,bb.replace('case 2','case E2').replace('case 3','case E3'))
     C('00ad8024',{'u8':'P1TjhP2In','s8':'P1TjaP2In','char':'P1TjcP2In'}[ty],z+h+FE+'extern "C" void fn_00ad9340(void*);\n'+TBS[0]+MM+IN+TT+g)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],180); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
