from qs import *
Q='template <class T, class L> inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }\n'
V=[];N=[]
d='struct C { u32 z[5]; u32 m_20; };\ntypedef C* D;\nstruct O { inline hkBool operator()(const D& a, const D& b) { return a->m_20 < b->m_20; } };\n'
def call(k): return ['void ff(D* a, int n) { quickSort(a, n, O()); }\n','void ff(D* a, int n) { quickSortRecursive(a, 0, n - 1, O()); }\n','void ff(D* a, int n) { quickSort(a, n, O()); } void fg(D* a, int n) { quickSort(a, n, O()); }\n'][k]
for q in ('','static ','inline ','static inline '):
    for k in range(3):
        V.append(PRE+d+BD.replace('> void','> '+q+'void')+Q+call(k)); N.append((q,k))
go('00e045b8',V,N)
