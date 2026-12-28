import sys,os;sys.argv=['x','1','1']
from vpd import *
B=dict((k,0) for k in AX);B.update({'ufn': 2, 'uc': 5, 'des': 1, 'fil': 2, 'cb': 2, 'grow': 3, 'mid': 2, 'site': 702, 'pwd': 3, 'old': 1, 'con': 1, 'd1': 1,'base':1})
O='  const T* pw_ = w.p; T* pw = (T*)pw_;\n'
def fin(a,v):
    s=gen(a,B,v); assert O in s
    return s.replace('struct Ic { T* p;','struct Ic { union { u32 u; T* p; };').replace(O,'  T* pw = base(w);\n')
if __name__=='__main__':
    for a in ('00c2fec0','00c303bc','00c30a08','00c31f48','00c32b8c'):
        V={'p':{'arr':'struct %s { u16 a[2]; };','impl':'struct %s { u16 a, b; };'},'q':{'s':'struct %s { u8 a, b; u16 c; };','arr':'struct %s { u8 a[2]; u16 c; };'}}[FN[a][0]]
        T=bat.target(a)
        for k,v in V.items():
            s=fin(a,v); r=compf('8insert_nE',1,s,['-O2']); print(a,k,(bat.sc(T,r[1]),len(T),len(r[1])) if r!='x' else ERR[-1][-300:]); open(S+'/va_%s_%s.cpp'%(a,k),'w').write(s)
