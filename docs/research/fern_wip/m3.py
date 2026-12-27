from hj import *
from hk1 import *
import itertools
P=lambda xs:[' '.join(p) for p in itertools.permutations(xs)]
BB=['m_a = c;','m_12 = a;','m_16 = b;','m_20 = @{z};']
o=dict(V=['','virtual ~SR() {}','virtual ~SR();'],V2=['','virtual ~CR() {}','virtual ~CR();'],cc=['CR() {}','','CR() { m_a = 0; }'],
 D=['{ @{B} }',': m_12(a), m_16(b), m_20(@{z}) { m_a = c; }',': m_12(a), m_16(b) { m_a = c; m_20 = @{z}; }',': m_12(a), m_16(b) { m_20 = @{z}; m_a = c; }'],B=P(BB),z=['0','false'],it=['int','u32'],vb=['virtual void n() const;',''],vd=['virtual void o() const;',''])
B='''struct CR : hkReferencedObject { const char* m_a; @{cc} @{V2} @{vb} };
struct SR : CR { const void* m_12; const void* m_16; @{it} m_20; SR(const void* a, const void* b, const char* c); @{V} @{vd} };
SR::SR(const void* a, const void* b, const char* c) @{D}'''
go('00cf1eec','._ZN2SRC1EPKvS1_PKc',B,o,20,[('._ZN2SRC2EPKvS1_PKc','00cf1f80')])
o['z']=['1','true']
go('00cf1fbc','._ZN2SRC1EPKvS1_PKc',B,o,20,[('._ZN2SRC2EPKvS1_PKc','00cf1ff8')])
