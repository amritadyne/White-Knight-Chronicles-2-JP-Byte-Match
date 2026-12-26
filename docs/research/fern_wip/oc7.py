import oc5; from oc5 import *
F.clear()
RMs=['static inline bool rm(XP h, X* x) { if (unlikely(x == 0)) return false; XP p = h; X* c = *p; while (c != x && c != 0) { p = &c->nx; c = *p; } if (x == 0) return false; *p = x->nx; x->nx = 0; return true; }\n',
 'static inline bool rm(XP h, X*& x) { if (!likely(x != 0)) return false; XP p = h; X* c = *p; while (c != x && c != 0) { p = &c->nx; c = *p; } if (x == 0) return false; X* n = x->nx; *p = n; x->nx = 0; return true; }\n',
 'static inline bool rm(XP h, X* x) { if (unlikely(x == 0)) return false; XP p = h; while (*p != x && *p != 0) p = &(*p)->nx; if (*p == 0) return false; *p = x->nx; x->nx = 0; return true; }\n']
RMs=[r.replace('XP','X**') for r in RMs]
M_='struct M { u64 z[5]; };\n'
CASR='''static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
'''
CASR2='static inline u32 casr(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return r; } while (!__stwcx(p, n)); return o; }\n'
ALX='struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };\n'
S1b0=stf('Al*','fn_00acf1b0',['T*']); S628=stf('void','fn_00ad1628',['T*','X*'])
E1='extern "C" { void fn_00aca3e8(void*); void fn_00acf114(void*, int); void fn_00ae268c(void*); }\n'
FE2=FE.replace('struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); };\n','')
for cr in (CASR,CASR2):
 for d in (ADD[0],ADD[1]):
  for lp in ('u32 o; do { o = ld(&t->hd); x->nx = (X*)o; } while (unlikely(casr(&t->hd, o, (u32)x) != o)); ','u32 o, r; do { o = ld(&t->hd); x->nx = (X*)o; r = casr(&t->hd, o, (u32)x); } while (unlikely(r != o)); ','for (;;) { u32 o = ld(&t->hd); x->nx = (X*)o; if (likely(casr(&t->hd, o, (u32)x) == o)) break; } '):
   for w in range(2):
    a='x->mg = 0x66696f53; Al* al = fn_00acf1b0(t); al->v1(x, 0x10400303, 0, 0); '.replace('66696f53','%08x'%((26217<<16)|28499))
    b='fn_00aca3e8(x); x->ow = t; '+lp
    C('00ad1628','P1TP1X',z+AT+cr+d+FE+'struct T; struct X { X* nx; u32 z[6]; u32 fl; u32 z2[31]; T* ow; u32 z3[15]; u32 mg; };\nstruct T { u32 z[130]; volatile u32 hd; u32 z2[5]; u32 n; };\n'+E1+S1b0+'void f(T* t, X* x) { fn_00acaa14(x, 2, 0); add(&t->n, -1); %s }'%['if (unlikely(x->fl & 0x800)) { %s} else { %s}'%(a,b),'if (likely((x->fl & 0x800) == 0)) { %s} else { %s}'%(b,a)][w])
for r in RMs:
 for lk in ('fn_00adfe40(&t->m); %s fn_00adfd88(&t->m); ','M* m = &t->m; fn_00adfe40(m); %s fn_00adfd88(m); '):
  for w in range(4):
   b=['if (likely(x != 0)) { L }','if (unlikely(x == 0)) return; L'][w&1]
   el=['t->n--; if (unlikely(x->fl & 0x80)) { fn_00ae268c(x); fn_00acf1b0(t)->v1(x, 0x10300003, 0, 0); } else { x->w84 = 0; x->t = t; x->nx = t->fr; t->fr = x; }','t->n--; if (unlikely((x->fl & 0x80) != 0)) { fn_00ae268c(x); fn_00acf1b0(t)->v1(x, 0x10300003, 0, 0); } else { x->w84 = 0; x->t = t; push(&t->fr, x); }'][w>>1]
   C('00ad3ea4','P1TP1X',z+FE+'struct T; struct X { u32 z[2]; T* t; X* nx; u32 z2[8]; u8 q[32]; u32 fl; u32 w84; };\n'+M_+r+'static inline void push(X** h, X* x) { x->nx = *h; *h = x; }\nstruct T { u64 z[2]; M m; u32 z2[128]; X* fr; X* l; int n; };\n'+E1+S1b0+'void f(T* t, X* x) { %s }'%b.replace('L',lk%('if (likely(rm(&t->l, x))) { fn_00acf114(x->q, 0); %s }'%el)))
 for d in ('static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (!cas(p, o, o | f)); }\n',):
  for w in range(4):
   b=['if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { L }','if (!likely(fn_00c5f334(t))) return; if (!likely(fn_00c5eb70(x))) return; L'][w&1]
   l=['fn_00adfe40(&t->m); bool r = rm(&t->l, x); fn_00adfd88(&t->m); if (r) fn_00ad1628(t, x);','fn_00adfe40(&t->m); if (rm(&t->l, x)) { fn_00adfd88(&t->m); fn_00ad1628(t, x); return; } fn_00adfd88(&t->m);'][w>>1]
   C('00ad536c','P1TP1X',z+AT+d+FE+'struct T; struct X { X* nx; u32 z[11]; volatile u32 fl; };\n'+M_+r+'struct T { u64 z[15]; M m; u32 z2[95]; X* l; };\n'+S628+'void f(T* t, X* x) { %s }'%b.replace('L','orf(&x->fl, 0x300); '+l))
# 8024
IN='struct In { u32 z[2]; void* op; u32 z3; s64 t0, t1; u32 w32; struct Q { u32 a; volatile u32 b; }* q; };\n'
for lkw in range(3):
 for sw in range(2):
   lk=lambda m,s: ['fn_00adfe40(&t->%s); %s fn_00adfd88(&t->%s); '%(m,s,m),'{ M* m_ = &t->%s; fn_00adfe40(m_); %s fn_00adfd88(m_); } '%(m,s),'{ Lk l_(&t->%s); %s } '%(m,s)][lkw]
   for dq in ('p->q->b; ',''):
    c3='fn_00c5f334(t); add(&t->n, 1); '+lk('a',dq+'p->t1 = tb(); '+lk('b','t->fl = true; fn_00adfcd8(&t->c); '))
    c2='p->t0 = tb(); if (unlikely(sg.fl & 1)) fn_00ad9340(p->op); '
    for hd in ('if (ev != 2 && ev != 3) return 0x80010707; fn_00c5eb70(p->op); ','if (ev < 2 || ev > 3) return 0x80010707; fn_00c5eb70(p->op); '):
     b=[hd+'if (ev == 2) { %sreturn 0; } T* t2 = t; %sreturn 0;'%(c2,c3.replace('t->','t2->').replace('p2->','p->') if 0 else c3),'int r = 0x80010707; '+hd.replace('return 0x80010707;','goto x;')+'if (ev == 2) { %s} else { %s} r = 0; x: return r;'%(c2,c3)][sw]
     C('00ad8024','P1TjhP2In',z+AT+ADD[0]+FE+'extern "C" void fn_00ad9340(void*);\n'+TBS[0]+'struct M { u32 z[10]; };\nstruct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };\n'+IN+'struct T { u32 z[14]; M a; u32 z2[26]; M b; M c; u8 z3[76]; bool fl; u8 z4[127]; u32 n; };\nint f(T* t, u32, u8 ev, In* p) { %s }'%b)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],60); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
