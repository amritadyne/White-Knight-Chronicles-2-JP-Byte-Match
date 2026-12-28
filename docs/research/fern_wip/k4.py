from k3 import *
fs=[]
M={'a':'r->a = e->a;','b':'r->b = e->b;','k':'r->k = e->k;'}
R2='struct V3 { __vector float v; V3() {} V3(const V3& o) : v(o.v) {} V3& operator=(const V3& o) { v = o.v; return *this; } };\n'
for rs,k,p,pre,f in itertools.product(('struct R { V3 a, b; %s k; };\n','struct R { __vector float a, b; %s k; };\n'),('u32','float','void*'),itertools.permutations('abk'),('R* r = a->p + a->n;','R* r = &a->p[a->n];','u32 i = a->n; R* r = a->p + i;'),('if (a->n < a->cap) { %s ++a->n; } return 0;','if (a->n >= a->cap) return 0; %s ++a->n; return 0;','if (a->cap > a->n) { %s set(a, a->n + 1); } return 0;')):
    fs.append(R2+rs%k+'struct L { u32 z0; u32 n; u32 cap, z[4]; R* p; };\nstatic inline void set(L* a, u32 n) { a->n = n; }\nextern "C" int @(L* a, const R* e) { '+f%(pre+' '+' '.join(M[x] for x in p))+' }\n')
for fl in (['-O2'],['-O2','-fno-strict-aliasing']): r=G('00bddcd4',fs,D=30,fl=fl); print(r[3][-300:])
