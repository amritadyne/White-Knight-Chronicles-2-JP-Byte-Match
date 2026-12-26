from od3 import z,A3,FE,TBS,MM,IN
def gen(g):
    rc=g.rc
    dq=rc(['p->q->b; ','p->q->b; ','volatile u32 q = p->q->b; ','(void)p->q->b; '])
    sg=rc(['sig(); ','fn_00adfe40(&b); fl = true; fn_00adfcd8(&c); fn_00adfd88(&b); '])
    ad=rc(['add(&n, 1); ','volatile u32* q_ = &n; add(q_, 1); '])
    ok=rc(['fn_00c5f334(this); ','bool k = fn_00c5f334(this); ','if (fn_00c5f334(this)) {} '])
    d=ok+ad+'fn_00adfe40(&a); %sp->t1 = tb(); %sfn_00adfd88(&a); '%(dq,sg)
    T='struct T { u32 z[14]; M a; u32 z2[26]; M b; M c; u8 z3[76]; bool fl; u8 z4[127]; u32 n;\n void sig() { fn_00adfe40(&b); fl = true; fn_00adfcd8(&c); fn_00adfd88(&b); }\n void done(In* p) { %s} };\n'%d
    s2=rc(['static inline void st(In* p) { p->t0 = tb(); if (unlikely(sg.fl & 1)) fn_00ad9340(p->op); }\n','static inline void st(In* p) { s64 n = tb(); p->t0 = n; if (unlikely(sg.fl & 1)) fn_00ad9340(p->op); }\n'])
    rt=rc(['int','u32']); r0=rc(['int','u32'])
    E='0x80010707'
    m=rc([0,1,2,3,4,5,6])
    t2=rc(['t->done(p); ','T* t2 = t; t2->done(p); ','t->done(p); '])
    ch=rc(['ev == 2 || ev == 3','ev >= 2 && ev <= 3','(u8)(ev - 2) <= 1'])
    e2=rc(['ev == 2','ev != 3','!(ev != 2)'])
    o='fn_00c5eb70(p->op); '
    b=['%s r = %s; if (%s) { %sif (%s) st(p); else %sr = 0; } return r;'%(r0,E,ch,o,e2,'{ '+t2+'} '),
       '%s r = %s; if (%s) { %sif (%s) { st(p); r = 0; } else { %sr = 0; } } return r;'%(r0,E,ch,o,e2,t2),
       'if (!(%s)) return %s; %sif (%s) { st(p); return 0; } %sreturn 0;'%(ch,E,o,e2,t2),
       '%s r; if (%s) { %sif (%s) { st(p); } else { %s} r = 0; } else r = %s; return r;'%(r0,ch,o,e2,t2,E),
       '%s r = %s; switch (ev) { case 2: case 3: %sif (%s) st(p); else { %s} r = 0; } return r;'%(r0,E,o,e2,t2),
       '%s r = 0; if (%s) { %sif (%s) { st(p); } else { %s} } else r = %s; return r;'%(r0,ch,o,e2,t2,E),
       '%s r = %s; switch (ev) { case 2: %sst(p); r = 0; break; case 3: %s%sr = 0; break; default: break; } return r;'%(r0,E,o,o,t2)][m]
    return z+A3[0]+FE+'extern "C" void fn_00ad9340(void*);\n'+TBS[0]+MM+IN+T+s2+rt+' f(T* t, u32, u8 ev, In* p) { %s }'%b
