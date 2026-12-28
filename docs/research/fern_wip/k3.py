from tr import *
import os,itertools
S=os.environ['S']; W='#include "wkc2.h"\n'
def G(a,fs,**k): return go(a,[W+f for f in fs],out=S+'/h_%s.cpp'%a,**k)
def put(a,c,fl='sg'):
    s=open(S+'/h_%s.cpp'%a).read(); open(S+'/q3/%s_%s.cpp'%(fl,a),'w').write('// '+c+'\n'+s)
if __name__=='__main__':
    put('00bdf938','Grows an array of 236-byte records.')
    fs=[]
    R2='struct V3 { __vector float v; V3() {} V3(const V3& o) : v(o.v) {} V3& operator=(const V3& o) { v = o.v; return *this; } };\n'
    for rs,k,n,body,f in itertools.product(('struct R { V3 a, b; %s k; };\n','struct R { __vector float a, b; %s k; };\n','struct R { __vector float a, b; %s k; R& operator=(const R& o) { a = o.a; b = o.b; k = o.k; return *this; } };\n'),('u32','int'),('u32','int'),('a->p[a->n] = *e;','R* r = a->p + a->n; r->a = e->a; r->b = e->b; r->k = e->k;','new (a->p + a->n) R(*e);','a->at(a->n) = *e;'),('if (a->n < a->cap) { %s ++a->n; } return 0;','if (a->n >= a->cap) return 0; %s ++a->n; return 0;','if (a->cap <= a->n) return 0; %s a->n = a->n + 1; return 0;')):
        fs.append('inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n'+R2+rs%k+'struct L { u32 z0; %s n; u32 cap, z[4]; R* p; R& at(u32 i) { return p[i]; } };\nextern "C" int @(L* a, const R* e) { '%n+f%body+' }\n')
    for fl in (['-O2'],['-O2','-fno-strict-aliasing'],['-O3']): G('00bddcd4',fs,D=30 if fl==['-O2'] else 0,fl=fl)
