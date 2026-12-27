import qc1,bat
from qc1 import *
o1['PT']=['V2 v;','V v;']
o1['Va']=['a->p.v','a1->p.v','p->v','(const V&)p->v','(const V&)a->p.v','(const V&)a1->p.v']; o1['Vb']=['q->v','(const V&)q->v','b->p.v','b1->p.v']
o1['VQ']=['!nv.eq(av) && bv.eq(av)','!(nv == av) && bv == av','nv != av && bv == av','!av.eq(nv) && bv.eq(av)','!nv.eq(av) && av.eq(bv)','!av.nl() && bv.eq(av)','av.ov(bv)','av.vv(bv)','av.vw(bv)','av.ow(bv)']
o1['VS']=['const V& av, const V& bv','V& av, V& bv']; o1['VS'].pop()
o1['NQ']=['a.s && b.s && fn_00bc97a0(a.s, b.s) == 0','a.s != 0 && b.s != 0 && !fn_00bc97a0(a.s, b.s)','a.gs() && b.gs() && fn_00bc97a0(a.gs(), b.gs()) == 0','a.eq(b)','a.eq(&b)','a.em() && b.em() && fn_00bc97a0(a.s, b.s) == 0']
o1['NA']=['const Nm& a, const Nm& b','const Nm& b, const Nm& a']; o1['NA'].pop()
def g3(c):
    x=g(c)
    x=x.replace('struct P { int ty; s8 er; Nm nm; V v; };','struct V2 : V {}; struct P { int ty; s8 er; Nm nm; %s };'%c['PT'])
    x=x.replace('{ return !nv.eq(av) && bv.eq(av); }','{ return %s; }'%c['VQ'])
    x=x.replace('{ return a.s && b.s && fn_00bc97a0(a.s, b.s) == 0; }','{ return %s; }'%c['NQ'])
    x=x.replace('struct Nm { const char* s; s8 h; };','struct Nm { const char* s; s8 h; const char* gs() const { return s; } bool em() const { return s != 0; } bool eq(const Nm& o) const { return s && o.s && fn_00bc97a0(s, o.s) == 0; } bool eq(const Nm* o) const { return s && o->s && fn_00bc97a0(s, o->s) == 0; } };')
    return x
if __name__=='__main__': desc(a,o1,g3,100)
