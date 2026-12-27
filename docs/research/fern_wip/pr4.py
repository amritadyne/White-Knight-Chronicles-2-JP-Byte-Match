import pr3,pr1,pr2
from pr3 import *
g12=o1['G'][12]; print(g12)
o1['G']=[g12]+[g12.replace(x,y) for x,y in (('P* q = &b->p; ',''),)]+[x for x in o1['G'] if 'vq(a->p.v, b->p.v)' in x][:8]
o1['Q']=['a == o.a && b == o.b && c == o.c && d == o.d && e == o.e','o.a == a && o.b == b && o.c == c && o.d == d && o.e == e']
o1['VQ']=['return !nv.eq(av) && bv.eq(av);','return !av.eq(nv) && av.eq(bv);','return !nv.eq(av) && av.eq(bv);','return !av.eq(nv) && bv.eq(av);','return !(nv == av) && bv == av;','return !(av == nv) && av == bv;','return av != nv && av == bv;','return av != nv && bv == av;','return !veq(av, nv) && veq(av, bv);','return !veq(nv, av) && veq(bv, av);','return !veq(av, nv) && veq(bv, av);','return !veq(nv, av) && veq(av, bv);']
pr1.h=pr1.h.replace('return !nv.eq(av) && bv.eq(av); }','@W }').replace('struct Op {','static inline bool operator==(const V& x, const V& o) { return x.a == o.a && x.b == o.b && x.c == o.c && x.d == o.d && x.e == o.e; }\nstatic inline bool operator!=(const V& x, const V& o) { return !(x == o); }\nstatic inline bool veq(V x, const V& o) { return x.a == o.a && x.b == o.b && x.c == o.c && x.d == o.d && x.e == o.e; }\nstruct Op {',1)
o1['Y']=['y >= x && y < e','x <= y && y < e','x <= y && e > y','y >= x && e > y']
o1['X3']+=['if (x < y + a->a128 && e > y + a->a128)','if (x < y + a->a128 && y + a->a128 < e)','if (y + a->a128 > x && e > y + a->a128)']
o1['Z']=['a->a128 -= n; a->a112 += n; a->a176 += n; a->a144 = d + n;','a->a112 += n; a->a176 += n; a->a144 = d + n; a->a128 -= n;','a->a144 = d + n; a->a112 += n; a->a176 += n; a->a128 -= n;','a->a112 += n; a->a144 = d + n; a->a176 += n; a->a128 -= n;','a->a144 = d + n; a->a128 -= n; a->a112 += n; a->a176 += n;','a->a128 -= n; a->a144 = d + n; a->a112 += n; a->a176 += n;','a->a112 += n; a->a128 -= n; a->a144 = d + n; a->a176 += n;']
def g3(c):
    pr1.body_=body
    s=g2(c).replace('@W',c['VQ'])
    return s.replace('y >= x && y < e',c['Y']).replace(o1['Z'][0],c['Z'])
if __name__=='__main__': desc(a,o1,g3,100)
