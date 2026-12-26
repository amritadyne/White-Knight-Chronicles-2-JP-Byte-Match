import od2; from od2 import *
F.clear()
XD='struct T; struct X { X* nx; u32 z[6]; u32 fl; u32 z2[31]; T* ow; u32 z3[15]; u32 mg; };\n'
for h in A3[:1]:
 for pu in ('static inline void push(volatile u32* h, X* x) { u32 o; do { o = ld(h); x->nx = (X*)o; } while (unlikely(CS)); }\n','static inline void push(volatile u32* h, X* x) { X* o; do { o = (X*)ld(h); x->nx = o; } while (unlikely(CS)); }\n'):
  for cs_ in ('casr(h, (u32)o, (u32)x) != (u32)o','!cas(h, (u32)o, (u32)x)'):
   for w in range(4):
    a='x->mg = %s; '%hex((26217<<16)|28499)+['Al* al = fn_00acf1b0(t); al->v1(x, 0x10400303, 0, 0); ','fn_00acf1b0(t)->v1(x, 0x10400303, 0, 0); '][w>>1]
    b='fn_00aca3e8(x); x->ow = t; push(&t->hd, x); '
    C('00ad1628','P1TP1X',z+h+FE+XD+'struct T { u32 z[130]; u32 hd; u32 z2[5]; u32 n; };\n'+E1+S1b0+pu.replace('CS',cs_)+'void f(T* t, X* x) { fn_00acaa14(x, 2, 0); add(&t->n, -1); %s }'%['if (unlikely(x->fl & 0x800)) { %s} else { %s}'%(a,b),'if (unlikely(x->fl & 0x800)) { %sreturn; } %s'%(a,b)][w&1])
 S628x=S628
 for r in RMs:
  for w in range(6):
   o1=['orf(&x->fl, 0x300); ','volatile u32* fp = &x->fl; orf(fp, 0x300); ','x->fl.orr(0x300); '][w%3]
   ft='volatile u32 fl;' if w%3!=2 else 'At fl;'
   at='struct At { u32 v; void orr(u32 f) { orf(&v, f); } };\n'
   pre=['if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { %s }','if (likely(fn_00c5f334(t)) && okx(x)) { %s }'][w//3]
   l=o1+'fn_00adfe40(&t->m); if (rm(&t->l, x)) { fn_00adfd88(&t->m); fn_00ad1628(t, x); return; } fn_00adfd88(&t->m);'
   if w//3: pre='volatile u32* fq = &x->fl%s; if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { %%s }'%('.v' if w%3==2 else ''); l=l.replace(o1,'orf(fq, 0x300); ')
   C('00ad536c','P1TP1X',z+h+FE+at+'struct T; struct X { X* nx; u32 z[11]; %s };\n'%ft+M_+r+'struct T { u64 z[15]; M m; u32 z2[95]; X* l; };\n'+S628+'void f(T* t, X* x) { %s }'%(pre%l))
 for sig in (0,1,2):
  for ok_ in ('fn_00c5f334(this); ',):
   for ab in ('add(&n, 1); ',):
    TT='''struct T { u32 z[14]; M a; u32 z2[26]; M b; M c; u8 z3[76]; bool fl; u8 z4[127]; u32 n;
 void sig() { fn_00adfe40(&b); fl = true; fn_00adfcd8(&c); fn_00adfd88(&b); }
 void done(In* p) { fn_00c5f334(this); add(&n, 1); fn_00adfe40(&a); %sp->t1 = tb(); %sfn_00adfd88(&a); } };
'''
    for dq in ('p->q->b; ',):
     for sgg in ('sig(); ','fn_00adfe40(&b); fl = true; fn_00adfcd8(&c); fn_00adfd88(&b); '):
      c2='p->t0 = tb(); if (unlikely(sg.fl & 1)) fn_00ad9340(p->op); '
      b=['int r = 0x80010707; if (ev == 2 || ev == 3) { fn_00c5eb70(p->op); if (ev == 2) { %s} else t->done(p); r = 0; } return r;'%c2,'int r = 0x80010707; if (ev == 2 || ev == 3) { fn_00c5eb70(p->op); if (ev != 2) { t->done(p); r = 0; } else { %sr = 0; } } return r;'%c2,'int r; if (ev == 2 || ev == 3) { fn_00c5eb70(p->op); if (ev == 2) { %s} else t->done(p); r = 0; } else r = 0x80010707; return r;'%c2][sig]
      C('00ad8024','P1TjhP2In',z+h+FE+'extern "C" void fn_00ad9340(void*);\n'+TBS[0]+MM+IN+TT%(dq,sgg)+'int f(T* t, u32, u8 ev, In* p) { %s }'%b)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
