import ql1b
from ql1b import *
from itertools import permutations,product
o1['VS']=[' '.join('%s = p->%s;'%(x,x) for x in p) for p in permutations('abcde')]
o1['VT']=['%s a; %s b; %s c;'%p for p in product(['void*','u32','int'],repeat=3)]
o1['VE']=['u32 e;','int e;','void* e;','bool e;','const char* e;','float e;']
o1['NE']+=['v == nv','unlikely(v == nv)','nv == v']
_g2=ql1b.g
eqs=['return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e;','return e == o.e && a == o.a;']
def g3(c): return _g2(c).replace('bool eq(const V& o) const {','bool operator==(const V& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; } bool eq(const V& o) const {',1)
if __name__=='__main__': desc(a,o1,g3,105)
