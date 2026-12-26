import ob1; _o=ob1._o; from ob1 import *
import oa4; from oa4 import AT,AT2,AT3,ADD,FE
F.clear()
XT='struct X { X* nx; u32 z4; u64 v; bool b; };\n'
RM=['static inline bool rm(X** h, X* x) { if (unlikely(x == 0)) return false; for (X** p = h; *p; p = &(*p)->nx) if (*p == x) { *p = x->nx; x->nx = 0; return true; } return false; }\n',
'static inline bool rm(X** h, X* x) { if (likely(x != 0)) { X** p = h; X* c; while ((c = *p) != 0) { if (c == x) { *p = x->nx; x->nx = 0; return true; } p = &c->nx; } } return false; }\n',
'static inline bool rm(X** h, X* x) { if (unlikely(x == 0)) return false; X** p = h; while (*p != x && *p != 0) p = &(*p)->nx; if (*p == 0) return false; *p = x->nx; x->nx = 0; return true; }\n',
'static inline bool rm(X** h, X* x) { if (unlikely(x == 0)) return false; X** p = h; while (*p != x) { if (*p == 0) return false; p = &(*p)->nx; } *p = x->nx; x->nx = 0; return true; }\n',
'static inline X* rm(X** h, X* x) { if (unlikely(x == 0)) return 0; X** p = h; X* c = *p; while (x != c && c != 0) { p = &c->nx; c = *p; } if (c == 0) return 0; *p = x->nx; x->nx = 0; return x; }\n',
'static inline bool rm(X** h, X* x) { if (unlikely(x == 0)) return false; X** p = h; for (;;) { X* c = *p; if (c == x) break; if (c == 0) return false; p = &c->nx; } if (x == 0) return false; *p = x->nx; x->nx = 0; return true; }\n']
S21=stf('X*','fn_00ad2178',['void*','X*'])
M_='struct M { u64 z[5]; };\n'
for rm in RM:
 for lk in ('fn_00adfe40(&t->m); %s fn_00adfd88(&t->m);',):
  for tst in ('rm(&t->l, x)','rm(&t->l, x) != 0'):
   for o in ('x->v = v; x->b = b; ','x->b = b; x->v = v; '):
    C('00ad7ef0','P1TP1Xyb',z+XT+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+rm+'void f(T* t, X* x, u64 v, bool b) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { %s } }'%(lk%('if (%s) { %sfn_00ad2178(t, x); }'%(tst,o))))
TM='struct Tm { double d; };\nextern Tm tm __asm__("lbl_TM");\n'+TBS[0]
A=[x for x in toc('00ad9350') if 0x1208000<=x<0x1209000]
fA=[x for x in A if _o.read(x,1)==b'%'][0]; N=[x for x in A if x!=fA]
for nw in NOW:
  for tst in ('o->st >= 9 && o->st <= 11','o->st - 9 <= 2u','o->st == 9 || o->st == 10 || o->st == 11'):
    for w in range(4):
     a1,a2=cs(N[0]),cs(N[1])
     pre,nm,t0=[('const char* n = (%s) ? %s : %s; '%(tst,a1,a2),'n','now()'),('float t0 = now(); const char* n = (%s) ? %s : %s; '%(tst,a1,a2),'n','t0'),('','(%s) ? %s : %s'%(tst,a1,a2),'now()'),('const char* n; if (%s) n = %s; else n = %s; '%(tst,a1,a2),'n','now()')][w]
     C('00ad9350','P2OpPKcyyi',Z2+TM+nw+'struct Op { u32 z[15]; int pr; u32 z2[36]; u32 st; };\nvoid f(Op* o, const char* s, u64 a, u64 b, int c) { %sfn_00adea8c(%s, %s, %s, o->pr, a, b, s, c); }'%(pre,cs(fA),t0,nm))
IN='struct In { u32 z[2]; void* op; u32 z3; s64 t0, t1; u32 w32; struct Q { u32 a; volatile u32 b; }* q; };\n'
for h in (AT+ADD[0],):
 for sw in range(3):
  for dq in ('p->q->b; ','u32 q = p->q->b; '):
   c3='fn_00c5f334(t); add(&t->n, 1); fn_00adfe40(&t->a); %sp->t1 = tb(); fn_00adfe40(&t->b); t->fl = true; fn_00adfcd8(&t->c); fn_00adfd88(&t->b); fn_00adfd88(&t->a); '%dq
   c2='p->t0 = tb(); if (unlikely(sg.fl & 1)) fn_00ad9340(p->op); '
   hd='if (ev != 2 && ev != 3) return 0x80010707; fn_00c5eb70(p->op); '
   b=[hd+'if (ev == 2) { %s} else { %s} return 0;'%(c2,c3),'int r = 0; switch (ev) { case 2: fn_00c5eb70(p->op); %sbreak; case 3: fn_00c5eb70(p->op); %sbreak; default: r = 0x80010707; } return r;'%(c2,c3),'int r = 0x80010707; if (ev == 2 || ev == 3) { fn_00c5eb70(p->op); r = 0; if (ev == 2) { %s} else { %s} } return r;'%(c2,c3)][sw]
   C('00ad8024','P1TvhP2In'.replace('v','j'),z+h+FE+'extern "C" void fn_00ad9340(void*);\n'+TBS[0]+M_.replace('u64 z[5]','u32 z[10]')+IN+'struct T { u32 z[14]; M a; u32 z2[26]; M b; M c; u8 z3[76]; bool fl; u8 z4[127]; u32 n; };\nint f(T* t, u32, u8 ev, In* p) { %s }'%b)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],60); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
