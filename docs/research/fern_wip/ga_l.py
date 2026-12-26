import os
from oc5 import z,FE,stf,AT,AT2,AT3,TBS
S21=stf('X*','fn_00ad2178',['void*','X*']); 
WH=os.environ.get('OPW','7ef0')
def rmf(g):
    rc=g.rc
    u=rc(['unlikely(x == 0)','!likely(x != 0)','!x','x == 0'])
    tst=rc(['*p != x && *p != 0','*p && *p != x','*p != 0 && x != *p','x != *p && *p'])
    k=rc([0,1,2,3,4])
    asg=rc(['*p = x->nx; x->nx = 0; ','*p = (*p)->nx; x->nx = 0; ','X* n = x->nx; *p = n; x->nx = 0; ','X* y = *p; *p = y->nx; y->nx = 0; '])
    chk=rc(['*p == 0','!*p','x == 0'])
    mem=rc([0,1]); hh='&hd' if mem else 'h'
    rt=rc(['bool','int'])
    if k==0: b='if (%s) return false; X** p = %s; while (%s) p = &(*p)->nx; if (%s) return false; %sreturn true; '%(u,hh,tst,chk,asg)
    elif k==1: b='bool r = false; if (!(%s)) { X** p = %s; while (%s) p = &(*p)->nx; if (!(%s)) { %sr = true; } } return r; '%(u,hh,tst,chk,asg)
    elif k==2: b='if (!(%s)) { X** p; for (p = %s; %s; p = &(*p)->nx) ; if (!(%s)) { %sreturn true; } } return false; '%(u,hh,tst,chk,asg)
    elif k==3: b='if (%s) return false; X** p = %s; X* c = *p; while (%s) { p = &c->nx; c = *p; } if (%s) return false; %sreturn true; '%(u,hh,tst.replace('*p','c'),chk.replace('*p','c'),asg)
    else: b='if (%s) return false; X** p = %s; for (;;) { if (*p == x) break; if (*p == 0) return false; p = &(*p)->nx; } if (%s) return false; %sreturn true; '%(u,hh,chk,asg)
    pa=rc(['X* x','X* const x','X*& x','X* const& x'])
    if mem: return 'struct LX { X* hd; %s rm(%s) { %s} };\n'%(rt,pa,b),'t->l.rm(x)'
    return 'struct LX { X* hd; };\nstatic inline %s rm(X** h, %s) { %s}\n'%(rt,pa,b),'rm(&t->l.hd, x)'
def gen(g):
    rc=g.rc
    if WH=='7ef0':
        d,c=rmf(g)
        o=''.join(g.sh(['x->v = v; ','x->b = b; ']))
        lk=rc(['fn_00adfe40(&t->m); %s fn_00adfd88(&t->m);','{ struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } } l(&t->m); %s }'])
        return z+'struct X { X* nx; u32 z4; u64 v; bool b; };\n'+FE+S21+'struct M { u64 z[5]; };\n'+d+'struct T { u64 z[7]; M m; u32 z2[108]; LX l; };\nvoid f(T* t, X* x, u64 v, bool b) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { %s } }'%(lk%('if (%s) { %sfn_00ad2178(t, x); }'%(c,o)))
    # counters
    old=rc(['u32','int']); pt=rc(['volatile u32*','volatile int*','u32*'])
    lw=rc(['__lwarx(%s)','(int)__lwarx(%s)','(u32)__lwarx(%s)'])%('(volatile u32*)p' if 'u32*'!=pt[9:] else 'p')
    cp=rc(['__lwarx(p)']); cst='(volatile u32*)p'
    ck=rc([0,1,2,3])
    cas=['static inline bool cas(%s p, %s o, %s n) { do { if (%s != o) return false; } while (!__stwcx(%s, n)); return true; }\n','static inline bool cas(%s p, %s o, %s n) { for (;;) { if (%s != o) return false; if (__stwcx(%s, n)) return true; } }\n','static inline bool cas(%s p, %s o, %s n) { u32 r; do { r = %s; if (r != o) return false; } while (__stwcx(%s, n) == 0); return true; }\n','static inline bool cas(%s p, %s o, %s n) { u32 r; do { r = %s; if (r != o) break; } while (!__stwcx(%s, n)); return r == o; }\n'][ck]%(pt,old,old,lw,cst)
    ld='static inline %s ld(%s p) { %s v = *%sp; __isync(); return v; }\n'%(old,pt,old,rc(['','(volatile u32*)']))
    a=rc(['o - 1','o + -1','o + d','n'])
    dec=rc(['{ %s o; do { o = ld(p); } while (!cas(p, o, A)); }','{ for (;;) { %s o = ld(p); if (cas(p, o, A)) return; } }','{ %s o = ld(p); while (!cas(p, o, A)) o = ld(p); }','{ %s o; do o = ld(p); while (cas(p, o, A) == false); }'])%old
    if a=='n': dec=dec.replace('cas(p, o, A)','cas(p, o, n)').replace('o = ld(p);','o = ld(p); n = o - 1;').replace('%s o;'%old,'%s o, n;'%old); 
    dec=dec.replace('A)',a+')')
    if a=='n' and 'n;' not in dec.split('ld')[0]: dec=dec.replace('{ for','{ %s n; for'%old).replace('{ %s o = ld'%old,'{ %s n, o = ld'%old)
    if a=='n' and 'while (cas' in dec: dec=dec.replace('do o = ld(p); n = o - 1;','do { o = ld(p); n = o - 1; }')
    dec=rc(['static inline ','inline '])+'void dec(%s p, int d) '%pt+dec+'\n'
    um=rc([0,1])
    An='struct An { %s v; %s g() { return ld(&v); } void d() { dec(&v, -1); } };\n'%(pt[:-1],old)
    M='struct M { u32 z[10]; };\n'
    uu=rc(['struct U { u16 a, b; };','struct U { u32 a; };'])+'\n'
    pre=rc(['','A']); 
    if WH=='1770':
        T='struct T { u32 z[50]; M m; M c; u8 z2[76]; bool fl; u8 z4[99]; An n; };\n'; fld='n'
        g1,d1=('a->g()','a->d()') if pre else ('t->n.g()','t->n.d()')
        s=rc(['%s; t->fl = true; fn_00adfcd8(&t->c); ','%s; t->fl = 1; fn_00adfcd8(&t->c); ','%s; M* c = &t->c; t->fl = true; fn_00adfcd8(c); '])%d1
        b='if (likely(fn_00c5f334(t))) { fn_00adfe40(&t->m); %sif (%s) { %s} fn_00adfd88(&t->m); }'%('An* a = &t->n; ' if pre else '',rc([g1+' != 0',g1,g1+(' > 0')]),s)
    else:
        T='struct T { u32 z[50]; M m; M c; u32 z2[20]; An n; };\n'
        g1,d1=('a->g()','a->d()') if pre else ('t->n.g()','t->n.d()')
        gg=rc([g1+' != 0',g1,'likely(%s != 0)'%g1])
        l='fn_00adfe40(&t->m); %s; fn_00adfcd8(&t->c); fn_00adfd88(&t->m); '%d1
        p='An* a = &t->n; ' if pre else ''
        b=rc(['if (likely(fn_00c5f334(t))) { P if (G) { L} }','if (!likely(fn_00c5f334(t))) return; P if (!(G)) return; L','if (likely(fn_00c5f334(t))) { P if (!(G)) return; L}']).replace('P',p).replace('G',gg).replace('L',l)
    h='#include <ppu_intrinsics.h>\n'
    return z+h+ld+cas+dec+An+FE+uu+M+T+'void f(T* t, U u) { %s }'%b
