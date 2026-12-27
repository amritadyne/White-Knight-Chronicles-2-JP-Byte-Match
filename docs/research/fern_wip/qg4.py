import qg3
from qg3 import *
import qg2
SH=qg2.h
o1['DV']=o1['DV'][::-1]; o1['C16']=['X* x = m->x; if (m->a == 0 && m->id == (void*)t) { m->er = 0; break; } @RR fn_00acc2d0(t, o, q, p, x->s);','const X* x0 = m->x; if (m->a == 0 && m->id == (void*)t) { m->er = 0; break; } X* x = (X*)x0; @RR fn_00acc2d0(t, o, q, p, x->s);','X* x = m->x; if (mine(t, m)) { m->er = 0; break; } @RR fn_00acc2d0(t, o, q, p, x->s);']
o1['OW']=o1['OW'][::-1]; o1['OA']=[o1['OA'][2]]+o1['OA']
o1['CD']=['(T_tw*)t == (T_tw*)m->a','t == m->a','m->a == t','t1 == m->a','m->a == t1','(void*)t == (void*)m->a','(u32)t == (u32)m->a','isa(m, t)','isa(m, t1)','isb(t, m)','isb(t1, m)','(void*)t1 == m->a','(int)t == (int)m->a','!((u32)t ^ (u32)m->a)','(u32)t - (u32)m->a == 0']
o1['AT']=['T* a;','T_tw* a;','void* a;','u32 a;','const void* a;']
o1['SG']=['T* t','T_tw* t1','u32 t1','void* t1','T* const t']
def g4(c):
    x=g3(c)
    x=x.replace('struct T { virtual','struct T_tw; struct T { virtual',1) if 0 else x
    x=x.replace('u32 z; T* a; void* id;','u32 z; %s void* id;'%c['AT']).replace('struct Md {','struct T_tw; struct Md {',1)
    x=x.replace('static inline bool own','static inline bool isa(const Md* m, const void* t) { return m->a == t; }\nstatic inline bool isb(const T* t, const Md* m) { return t == m->a; }\nstatic inline bool own',1)
    i=x.rindex('void f(T* t,'); y=x[i:]
    sg=c['SG']; pre=' T_tw* t1 = (T_tw*)t; ' if '1' not in sg else ' T* t = (T*)t1; '
    y=y.replace('void f(T* t, Op* o) {','void f(%s, Op* o) {%s'%(sg,pre),1)
    return x[:i]+y
if __name__=='__main__': desc(a,o1,g4,105)
