import pr4,pr1
from pr4 import *
pr1.h=pr1.h.replace('struct V { u32 a, b, c; u64 d; u32 e;','struct V; extern "C" const V nv; struct V { u32 a, b, c; u64 d; u32 e; bool nl() const { return eq(nv); } bool nn() const { return nv.eq(*this); } bool vv(const V& o) const { return !nl() && eq(o); } bool vw(const V& o) const { return !nn() && eq(o); } bool ov(const V& o) const { return !nl() && o.eq(*this); } bool ow(const V& o) const { return !nn() && o.eq(*this); } bool e2(const V* q) const { const V& o = *q; return @Q; }').replace('extern "C" const V nv;','extern const V nv __asm__("lbl_0153d210");')
pr1.h=pr1.h.replace('static inline s64 mn','static inline bool in1(s64 v, s64 l, s64 h) { return v >= l && v < h; }\nstatic inline bool in2(s64 v, s64 l, s64 h) { return v > l && v < h; }\nstatic inline bool in3(const s64& v, const s64& l, const s64& h) { return v >= l && v < h; }\nstatic inline bool in4(const s64& v, const s64& l, const s64& h) { return v > l && v < h; }\nstatic inline s64 mn')
o1['Q']=o1['Q'][1:]+o1['Q'][:1]
o1['NV']=['']
G0=o1['G'][0]; g=[]
for av,bv in (('p->v','q->v'),('a->p.v','q->v'),('a->p.v','b->p.v'),('p->v','b->p.v')):
    for t in ('vq(A, B)','A.vv(B)','A.vw(B)','A.ov(B)','A.ow(B)','(!A.nl() && B.eq(A))','(!A.nn() && B.eq(A))','(!A.nn() && A.eq(B))','(!nv.eq(A) && B.eq(A))','(!A.eq(nv) && B.eq(A))','(!nv.eq(A) && A.eq(B))','(!A.e2(&nv) && B.e2(&A))','(!nv.e2(&A) && B.e2(&A))','(!nv.e2(&A) && A.e2(&B))'):
        g.append(G0.replace('vq(p->v, q->v)',t.replace('A',av).replace('B',bv)))
o1['G']=g
o1['Y']=['in1(y, x, e)','in3(y, x, e)']+o1['Y']
o1['X3']=['if (in2(y + a->a128, x, e))','if (in4(y + a->a128, x, e))']+o1['X3']
o1['Z']+=['a->a128 -= n; a->a112 = a->a112 + n; a->a176 = a->a176 + n; a->a144 = d + n;','a->a128 -= n; a->a144 += n; a->a112 += n; a->a176 += n;','a->a112 += n; a->a176 += n; a->a144 += n; a->a128 -= n;','a->a112 += n; a->a144 += n; a->a176 += n; a->a128 -= n;']
def g4(c):
    s=g2(c).replace('@W',c['VQ'])
    return s.replace('y >= x && y < e',c['Y']).replace(o1['Z'][0],c['Z'])
if __name__=='__main__': desc(a,o1,g4,105)
