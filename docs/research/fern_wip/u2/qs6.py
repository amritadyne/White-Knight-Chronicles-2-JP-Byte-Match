from qs3 import *
d='struct C { u32 z[5]; u32 m_20; };\ntypedef C* D;\nstruct O { inline hkBool operator()(const D& a, const D& b) { return a->m_20 < b->m_20; } };\n'
R=lambda *p: __import__('functools').reduce(lambda s,x:(s.replace(*x) if x[0] in s else 1/0),p,BD)
A={'base':BD,
'tail':R(('if (j < h) { d = j; goto begin; }','if (j < h) quickSortRecursive(a, j, h, less);'),('begin: ','')),
'ji':R(('int i, j;','int j, i;')),'pre':R(('j++;','++j;'),('i--;','--i;')),
'init':R(('int i, j;\nbegin: i = h; j = d;','\nbegin: int i = h; int j = d;')),
'jfirst':R(('i = h; j = d;','j = d; i = h;')),
'while1':R(('begin: i = h; j = d; {','while (true) { i = h; j = d; {'),('if (j < h) { d = j; goto begin; }','if (j < h) { d = j; } else return; }')),
'dowh':R(('begin: i = h; j = d; {','do { i = h; j = d; {'),('if (j < h) { d = j; goto begin; }','d = j; } while (j < h);')),
'swapf':'template <class T> static inline void sw(T& a, T& b) { T e = a; a = b; b = e; }\n'+R(('T e = a[i]; a[i] = a[j]; a[j] = e;','sw(a[i], a[j]);')),
'swapg':'template <class T> static inline void sw(T* a, int i, int j) { T e = a[i]; a[i] = a[j]; a[j] = e; }\n'+R(('T e = a[i]; a[i] = a[j]; a[j] = e;','sw(a, i, j);')),
'ret':R(('if (j < h) { d = j; goto begin; }','if (j >= h) return; d = j; goto begin;')),
'mid':R(('T m = a[(d + h) >> 1];','int k = (d + h) >> 1; T m = a[k];')),
'cconst':R(('L less)','const L less)')).replace('operator()(','operator()('),
'mid2':R(('begin: i = h; j = d; { T m = a[(d + h) >> 1];','begin: { T m = a[(d + h) >> 1]; i = h; j = d;')),
'pushi':R(('if (d < i) quick','if (i > d) quick')),
}
A['tail_ji']=A['tail'].replace('int i, j;','int j, i;'); A['tail_init']=A['tail'].replace('int i, j;\ni = h; j = d;','int i = h; int j = d;')
T=bat.target('00e045b8')
import contextlib,io
for k,b in A.items():
    dd=d.replace('const D& b) {','const D& b) const {') if k=='cconst' else d
    with contextlib.redirect_stdout(io.StringIO()): r,Rr=sweep('00e045b8',[(dd,b+Q)],0,256,3,0)
    q=min(range(len(r)),key=lambda i:r[i]); print(k,r[q],q*3,Rr[q][:200] if isinstance(Rr[q],str) else [sum('add r10,r28,r0'==x for x in Rr[q][1])], len(Rr[q][1]))
