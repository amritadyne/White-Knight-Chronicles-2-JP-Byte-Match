import itertools,re,os; S=os.environ['S']; import fl
W='#include "wkc2.h"\n'
G='/home/user/land/src/game/'
H=W+'''struct Ix { int z[3]; int id; int y[9]; u32 s; };
struct Mx { int z[5]; int n; Ix** a; };
struct Tx { int z[7]; int n; Mx** m; int y; int m_40[8]; };
static inline void cnt(Tx* t, int* c, u32 lim, int id) { u32 n = t->n; for (u32 i = 0; i < n; i++) { Mx* m = t->m[i]; u32 k = m->n; for (u32 j = 0; j < k; j++) { Ix* x = m->a[j]; if (x->id == id) { u32 s = x->s; if (s < lim) c[s]++; } } } }
'''
for a,l,i in (('00b23834',5,8),('00b238c8',3,10),('00b23960',2,3),('00b239f8',4,1)):
    fl.fl(a,[H+'void f(%s) { %scnt(t, t->m_40, %d, %d); }\n// as ._Z1fP2Tx %s\n'%(q,p,l,i,a) for q,p in (('Tx* t',''),('volatile Tx* t_c','Tx* t = (Tx*)t_c; '),('const Tx* t_c','Tx* t = (Tx*)t_c; '))])
s=open(G+'o3_00b2f264.cpp').read().replace('_00b2f264','')
print(re.findall(r'(?m)^.*\bf\(.*',s))
