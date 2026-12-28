import os,itertools
from swd import *
import bat
from bls import *
from multiprocessing.pool import ThreadPool
S=os.environ['S']
ST=['struct { u8 b[N * sizeof(T)]; } __attribute__((aligned(16)))']
Z=['static inline void zero(void* p, u32 n) { u8* q = (u8*)p; for (u32 i = 0; i < n; ++i) q[i] = 0; }','static inline void zero(void* p, u32 n) { u8* q = (u8*)p; while (n--) *q++ = 0; }','static inline void zero(void* p, u32 n) { char* q = (char*)p; for (u32 i = 0; i != n; i++) q[i] = 0; }','static inline void zero(void* p, u32 n) { for (u32 i = 0; i < n; ++i) ((u8*)p)[i] = 0; }','static inline void zero(void* p, int n) { u8* q = (u8*)p; for (int i = 0; i < n; ++i) q[i] = 0; }']
CT=['store() { zero(b, sizeof(b)); }','store() { zero(p(), sizeof(b)); }','store() { zero(this, sizeof(b)); }','store() { zero(b, N * sizeof(T)); }']
B=['    dr.p = items.p(); nr.p = nodes.p();\n    init(&nr, &dr, @N);','    nr.p = nodes.p(); dr.p = items.p();\n    init(&nr, &dr, @N);',' @I dr(items.p()), nr(nodes.p()) @{    init(&nr, &dr, @N);']
def gen(a,N,isz,z,ct,b,al):
    c=bls(a); body=B[b]; ini=''
    if '@I' in body: ini=' : dr(items.p()), nr(nodes.p())'; body='    init(&nr, &dr, @N);'
    return '''#include "wkc2.h"
struct node { u16 next, prev, index; };
struct item { u8 b[%d]; };
struct nref { node* p; nref() {} nref(node* q) : p(q) {} };
struct iref { item* p; iref() {} iref(item* q) : p(q) {} };
struct pool {
    nref* n; iref* d; u32 max, free;
    pool() __asm__("fn_%s");
    void init(nref* n, iref* d, u32 c) __asm__("fn_%s");
};
%s
template <class T, int N> struct store {
    u8 b[N * sizeof(T)]%s;
    T* p() { return (T*)b; }
    %s
}%s;
struct big : pool {
    store<item, %d> items;
    store<node, %d> nodes;
    iref dr;
    nref nr;
    big();
};
big::big()%s
{
%s
}
'''%(isz,c[0],c[1],Z[z],' __attribute__((aligned(16)))' if al else '',CT[ct],'' if al else ' __attribute__((aligned(16)))',N,N+2,ini,body.replace('@N',str(N)))
L=(('00c15d4c',16384,8),('00c15f14',48,2052),('00c1c568',1,72),('00c1c878',1024,36))
if __name__=='__main__':
    for a,N,sz in L:
        T=bat.target(a)
        def f(t):
            n,c=t; r=compf('_ZN3bigC1Ev',n,gen(a,N,sz,*c),['-O2']); return (bat.sc(T,r[1]),len(r[1]),c) if r!='x' else (9999,0,c)
        R=sorted(ThreadPool(2).map(f,list(enumerate(itertools.product(range(len(Z)),range(len(CT)),range(3),(0,1)))))); print(a,len(T),R[:3],[e[-200:] for e in ERR[:1]])
        if a=='00c15d4c':
            r=compf('_ZN3bigC1Ev',1,gen(a,N,sz,*R[0][2]),['-O2'])[1]
            import difflib
            for l in list(difflib.unified_diff(T,r,lineterm='',n=1))[:40]: print('  ',l)
