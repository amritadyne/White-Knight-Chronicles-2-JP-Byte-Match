# function pointer comparators
from qn import *
PV='struct C5; typedef C5* D;\n'
HB=PRE; HC=PRE+BM.replace('#define','#define')
def bld(d,sig,form,call=0,pre=PRE):
    q='template <class T, class L> static inline void quickSort(T* a, int n, L less) { if (n > 1) quickSortRecursive(a, 0, n - 1, less); }\n%s\nvoid ff(D* a, int n) { quickSort(a, n, cmpf); }\n'%sig
    return pre+d+NU[form].replace('class L> void','class L> inline void')+q
T4=[('%s cmpf(D a, D b);'),('%s cmpf(const D& a, const D& b);')]
for a,d,sg in (('00cc1b40',PV,T4[0]),('00ee2568',PV,T4[0]),('00e21a60',PV,T4[0]),('00e2d910','struct D { u32 a, b; };\n',T4[1]),('00e3ced0','struct D { u32 a, b, c, d; };\n',T4[1])):
    V=[];N=[]
    for r in ('hkBool','bool'):
        for f in ('base','ji','jd'):
            for pn,pre in (('c',PRE),('b',PRE+BM)):
                V.append(bld(d,sg%r,f,0,pre)); N.append((r,f,pn))
    go(a,V,N,0)
