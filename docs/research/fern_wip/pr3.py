import pr2,pr1
from pr2 import *
pr1.h=pr1.h.replace('int fn_00bc97a0(const char*, const char*);','int fn_00bc97a0(const char*, const char*) __attribute__((pure));')
o1['M']=o1['M'][3:]+o1['M'][:3]
o1['S']=['if (!%s && %s) return true; return %s;'%(x,y,z) for x in ('nv.eq(a->v)',) for y in ('b->v.eq(a->v)','a->v.eq(b->v)') for z in ('nmq(a->nm, b->nm)','a->nm.s && b->nm.s && fn_00bc97a0(a->nm.s, b->nm.s) == 0')]
same='''static inline bool sm(const V& av, const V& bv, const Nm& an, const Nm& bn) { if (!nv.eq(av) && bv.eq(av)) return true; return an.s && bn.s && fn_00bc97a0(an.s, bn.s) == 0; }
static inline bool vq(const V& av, const V& bv) { return !nv.eq(av) && bv.eq(av); }
static inline bool isP(const P* p) { return p->ty == 10 || p->ty == 6; }
static inline bool isO(const Op* o) { return o->p.ty == 10 || o->p.ty == 6; }
static inline bool isX(const Op* o) { const P* p = &o->p; return p->ty == 10 || p->ty == 6; }
'''
pr1.h=pr1.h.replace('static inline s64 mn',same+'static inline s64 mn')
g=[]
for t in ('isr(&%s->p.ty)','isP(&%s->p)','isO(%s)','isX(%s)'):
    for m in ('sm(a->p.v, b->p.v, a->p.nm, b->p.nm)','sm(a->p.v, q->v, p->nm, q->nm)','(vq(a->p.v, b->p.v) || nmq(a->p.nm, b->p.nm))','(vq(a->p.v, q->v) || nmq(p->nm, q->nm))','(vq(p->v, q->v) || nmq(p->nm, q->nm))','(vq(a->p.v, b->p.v) || nmq(p->nm, q->nm))','same(p, q)'):
        A=t%'a'; B_=t%'b'
        if 'q->' in m or 'p, q' in m:
            g.append('P* p = &a->p; if (!%s || a->a128 == 0) return 0; P* q = &b->p; if (!%s || !%s) return 0;'%(A.replace('&a->p','p',1).replace('p.ty','p->ty') if 'isr' in A or 'isP' in A else A,B_.replace('&b->p','q',1).replace('q.ty','&q->ty') if 'isr' in B_ or 'isP' in B_ else B_,m))
        else: g.append('if (!%s || a->a128 == 0 || !%s || !%s) return 0;'%(A,B_,m))
g=[x.replace('isr(p.ty)','isr(&p->ty)').replace('isr(&&','isr(&') for x in g]
o1['G']=o1['G'][1:2]+g; o1['H']=['if (b == a) return 0;']; o1['NV']=o1['NV'][:2]; o1['X3']=o1['X3'][1:2]+o1['X3'][:1]+o1['X3'][2:]; o1['K']=o1['K'][1:2]+o1['K'][:1]+o1['K'][2:]
if __name__=='__main__': desc(a,o1,g2,100)
