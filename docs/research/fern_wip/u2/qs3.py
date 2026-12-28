from qs import *
import sys
Q='template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }\nvoid ff(D* a, int n) { quickSort(a, n, O()); }\n'
def sweep(a,srcs,lo,hi,st=1,show=300):
    # declarations before (pos 0) the template
    V=[];N=[]
    for i,(p,q) in enumerate(srcs):
        for n in range(lo,hi,st): V.append(PRE+p+''.join('extern int d%d;'%k for k in range(n))+'\n'+q); N.append((i,n))
    return go(a,V,N,show)
if __name__=='__main__':
    d='struct C { u32 z[5]; u32 m_20; };\ntypedef C* D;\n'
    F=[(d+'struct O { inline hkBool operator()(const D& a, const D& b) { return a->m_20 < b->m_20; } };\n',BD+Q),(d+'struct O { inline hkBool operator()(D a, D b) { return a->m_20 < b->m_20; } };\n',BD+Q)]
    sweep('00e045b8',F,int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
