import re,sys
sys.argv=['x','00ad404c',sys.argv[1],'100']
from ql3 import *
i=B.index('if (h->fl & 0x200)'); j=B.index(';',i)+1; print(B[i:j]); B=B[:i]+'@F'+B[j:]
B=B.replace('@F','@Y',1)
o['Y']=['if (%s) %s'%(c0,s0) for c0 in ('h->fl & 0x200','(h->fl & 0x200) != 0','h2->fl & 0x200','h->bf()','h2->bf()','likely(h->fl & 0x200)') for s0 in ('o->fl |= 0x2000;','o2->fl |= 0x2000;','o->orf(0x2000);','o2->orf(0x2000);','o->fl = o->fl | 0x2000;','{ u32 k = o->fl; o->fl = k | 0x2000; }','orr(&o->fl, 0x2000);','orr(&o2->fl, 0x2000);')]
k=H.index('struct Op {'); H=H[:k]+H[k:].replace('u32 fl;','@Z',1)
print(re.search(r'struct Fh \{[^\n]{0,400}',H)[0]); print(re.search(r'struct Op \{[^\n]{0,400}',H)[0])
o['Z']=['u32 fl; void orf(u32 m) { fl |= m; }','int fl; void orf(int m) { fl |= m; }']
H=re.sub(r'(struct Fh \{[^\n]*?(?:int|u32) fl;)',r'\1 bool bf() const { return (fl & 0x200) != 0; }',H)
H=H.replace('static inline void cp(','template<class A> static inline void orr(A* p, u32 m) { *p |= m; }\nstatic inline void cp(',1)
_g=g
def g(c): 
    V='struct V { %s %s %s V() {} void set(const V* p) {%s} void se2(const V* p) {%s} V(const V& o) { const V* p = &o; %s } V& operator=(const V& o) { const V* p = &o; %s return *this; } void st(u32 A, u32 B, u32 C, u64 D, u32 E) { *(u32*)&a = A; *(u32*)&b = B; *(u32*)&c = C; d = D; *(u32*)&e = E; } bool eq(const V& o) const { %s } };'%(c['T'],c['D'],c['X'],c['P'],c['Q'],c['Q'],c['P'],c['E'])
    return (H.replace('@V',V)+B.replace('@I',c['I'])).replace('@Y',c['Y']).replace('@Z',c['Z'])
if __name__=='__main__': desc('00ad404c',o,g,100)
