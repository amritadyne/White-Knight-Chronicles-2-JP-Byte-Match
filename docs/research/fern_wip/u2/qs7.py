from qs3 import *
d='struct C { u32 z[5]; u32 m_20; };\ntypedef C* D;\nstruct O { inline hkBool operator()(const D& a, const D& b) { return a->m_20 < b->m_20; } };\n'
B0='''template <class T, class L> void quickSortRecursive(T* a, int d, int h, L less) { int i, j;
do { i = h; j = d; { T m = a[(d + h) >> 1];
  do { while (less(a[j], m)) j++; while (less(m, a[i])) i--; if (i >= j) { if (i != j) { T e = a[i]; a[i] = a[j]; a[j] = e; } i--; j++; } } while (j <= i); }
  if (d < i) quickSortRecursive(a, d, i, less); d = j; } while (j < h); }
'''
R=lambda *p: __import__('functools').reduce(lambda s,x:(s.replace(*x) if x[0] in s else 1/0),p,B0)
sg='template <class T> static inline void sw(T* a, int i, int j) { T e = a[i]; a[i] = a[j]; a[j] = e; }\n'
A={'base':B0,'dh':R(('while (j < h); }','while (d < h); }')),'ji':R(('int i, j;','int j, i;')),
'cm':R(('T m = a','const T m = a')),
'swg':sg+R(('T e = a[i]; a[i] = a[j]; a[j] = e;','sw(a, i, j);')),
'e2':R(('T e = a[i]; a[i] = a[j]; a[j] = e;','T e = a[j]; a[j] = a[i]; a[i] = e;')),
'ptr':R(('T e = a[i]; a[i] = a[j]; a[j] = e;','T* x = a + i; T* y = a + j; T e = *x; *x = *y; *y = e;')),
'ptrx':R(('T e = a[i]; a[i] = a[j]; a[j] = e;','T& x = a[i]; T e = x; x = a[j]; a[j] = e;')),
'ptry':R(('T e = a[i]; a[i] = a[j]; a[j] = e;','T& y = a[j]; T e = a[i]; a[i] = y; y = e;')),
'for':R(('do { i = h; j = d; {','for (;;) { i = h; j = d; {'),('d = j; } while (j < h); }','if (j >= h) break; d = j; } }')),
'wh':R(('do { i = h; j = d; {','while (d < h) { i = h; j = d; {'),('d = j; } while (j < h); }','d = j; } }')),
'iw':R(('do { while (less(a[j], m)) j++;','do { for (; less(a[j], m); j++) ;')),
'le':R(('if (i >= j) {','if (j <= i) {')),'le2':R(('while (j <= i);','while (i >= j);')),
}
T=bat.target('00e045b8')
if __name__=='__main__':
    import contextlib,io
    best=None
    for k,b in A.items():
        with contextlib.redirect_stdout(io.StringIO()): r,Rr=sweep('00e045b8',[(d,b+Q)],0,256,3,0)
        q=min(range(len(r)),key=lambda i:r[i]); print(k,r[q],q*3,[sum('add r10,r28,r0'==x for x in Rr[q][1])], len(Rr[q][1]))
        if best is None or r[q]<best[0]: best=(r[q],Rr[q][1])
    bat.show('00e045b8',best[1],2500)
