from qn import *
import sys
PV='struct C5; typedef C5* D;\n'
def bld(d,sig,b,pre=PRE):
    return (d,b.replace('class L> void','class L> inline void')+Q.replace('O()','cmpf').replace('void ff',sig+'\nvoid ff'),pre)
Z={'00cc1b40':(PV,'hkBool cmpf(D a, D b);'),'00e2e1e0':(PV,'hkBool cmpf(D a, D b);'),'00ee1f48':(PV,'hkBool cmpf(D a, D b);'),'00ee2568':(PV,'hkBool cmpf(D a, D b);'),
'00e21a60':(PV,'bool cmpf(D a, D b);'),'00e2d910':('struct D { u32 a, b; };\n','bool cmpf(const D& a, const D& b);'),'00e85e98':('struct D { u32 a, b; };\n','bool cmpf(const D& a, const D& b);'),'00e3ced0':('struct D { u32 a, b, c, d; };\n','bool cmpf(const D& a, const D& b);'),
'00e3d9d0':('struct D { u8 q; u8 r[3]; u32 b, c, d, e; D() { q = 0; } };\n','hkBool cmpf(const D& a, const D& b);')}
FM={k:NU[k] for k in('dpl','dx','gpl','gx','mdpl','mdx','mgpl','mgx','meo','mswf','mswg','amdpl','amdx','amgpl','amgx','ameo','amswf','amswg')}
if __name__=='__main__':
    for a in sys.argv[2:]:
        V=[];N=[]; st=int(sys.argv[1])
        for f in FM:
            p,q,pre=bld(*Z[a],FM[f])
            for n in range(0,1021,st): V.append(pre+p+''.join('extern int d%d;'%k for k in range(n))+'\n'+q); N.append((f,n))
        go(a,V,N,0 if st<1021 else 500)
