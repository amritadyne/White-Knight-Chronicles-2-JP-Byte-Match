import re
from pk8 import desc
from fx import *
from itertools import permutations,product
s=re.sub(r'\n// as.*','',open(S+'/hkok/00ad3a70.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M).replace('_00ad3a70','').replace('stub_fn_','fn_')
b=s.rindex('Op* f(T* t'); H=s[:b]; print(re.findall(r'struct (?:V|Op|At|Nm) \{.*',H))
m=re.search(r'struct V \{[^\n]*?((?:u32|int|void\*) a[^\n]*?\be;)',H); H=H[:m.start(1)]+'@V'+H[m.end(1):]
q=re.search(r'static inline void sn\([^\n]*',H); H=H.replace(q[0],'@N')
u=re.search(r'void set\(const V\* p\) ?\{[^}]*\}',H); H=H.replace(u[0],'void set(const V* p) { @P }')
F='return fail(t, o, 0x80010707); '
B='''Op* f(T* t, At* at, const char* path, void* d, s64 a, s64 b) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; @S @A if (unlikely(b < 0)) F if (unlikely(a < 0)) F @T return fn_00ad2178(t, o); }'''.replace('F',F)
st=['o->ty = 11;','o->st = 1;','o->a128 = b; o->a168 = b;','o->a144 = d; o->a192 = d;','o->a112 = a; o->a184 = a;']
o=dict(V=[m[1]]+[' '.join(t) for t in product(['void* a;','u32 a;'],['void* b;','u32 b;'],['void* c;','u32 c;'],['u64 d;','s64 d;'],['void* e;','u32 e;','int e;'])],
 N=[q[0],'static inline Nm& sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(n->s); return *n; }','static inline void sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }'],
 P=[' '.join('%s = p->%s;'%(x,x) for x in p) for p in permutations('abcde')],
 S=[' '.join(p) for p in permutations(st)],A=['sn(&o->nm, path); o->v.set(&nv);','sn(&o->nm, path); o->v = nv;'],
 T=[x.replace('F',F) for x in ('if (at) { if (at->fl & 0x3000) F }','if (at && (at->fl & 0x3000)) F','if (at && unlikely((at->fl & 0x3000) != 0)) F','if (unlikely(at != 0 && (at->fl & 0x3000) != 0)) F')])
def g(c):
    x=H+B
    for k in 'SATVNP': x=x.replace('@'+k,c[k])
    return x
desc('00ad3880',o,g,80)
