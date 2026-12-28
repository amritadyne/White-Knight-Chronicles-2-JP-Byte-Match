from k3 import *
import os,swd
S=os.environ['S']
print('-----')
T=bat.target('00bea250')
fs=[];nm=[]
Z=['x = 0; y = 0; z = 0; w = 0;','x = y = z = w = 0;','w = z = y = x = 0;','y = 0; z = 0; w = 0; x = 0;','y = 0; x = 0; z = 0; w = 0;','y = z = w = 0; x = 0;','x = 0; w = z = y = 0;']
TY=['void* x; u32 y, z, w;','u32 x, y, z, w;','u32 x; void* y; void* z; void* w;','char* x; u32 y; int z; u32 w;']
for z1,z2,m,t,o in itertools.product(range(7),range(7),range(6),range(4),range(2)):
    if t: continue
    mm=['struct V { W2 void zero() { Z2 } };\nstruct M { W2 void in() { Z1 rst(); } void rst() { V* v = (V*)this; v->zero(); } ~M() { in(); } };','struct V { W2 void zero() { Z2 } };\nstruct M { W2 void rst() { V* v = (V*)this; v->zero(); } ~M() { Z1 rst(); } };','struct V { W2 void zero() { Z2 } };\nstruct M { W2 void in() { Z1 } void rst() { V* v = (V*)this; v->zero(); } ~M() { in(); rst(); } };','struct M { W2 void in() { Z1 rst(this); } void rst(M* v) { v->zero(); } void zero() { Z2 } ~M() { in(); } };','struct V { W2 void zero() { Z2 } };\nstruct M { W2 void rst() { V* v = (V*)this; v->zero(); } void in() { rst(); } ~M() { Z1 in(); } };','struct M { W2 void z1() { Z1 } void z2() { Z2 } ~M() { z1(); M& r = *this; r.z2(); } };'][m]
    mm=mm.replace('W2','u32 x, y, z, w;').replace('Z1',Z[z1]).replace('Z2',Z[z2])
    cl=['struct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct @ : Bs { M a, b, c, d, e, f; virtual ~@(); };','struct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct Bt : Bs { virtual ~Bt() { } };\nstruct @ : Bt { M a, b, c, d, e, f; virtual ~@(); };'][o]
    fs.append(W+(mm+'\n'+cl+'\n@::~@() { }\n').replace('@','tab_00bea250')); nm.append((z1,z2,m,t,o))
def g(t):
    q=compf('_ZN12tab_00bea250D1Ev',t[0],t[1],fl)
    return (bat.sc(T,q[1]),t[0],len(q[1])) if q!='x' else (9999,t[0])
for fl in (['-O2'],['-O2','-fno-strict-aliasing']):
    R=sorted(ThreadPool(4).map(g,list(enumerate(fs)))); print(R[:5],[nm[r[1]] for r in R[:4]]); print(swd.ERR[:1])
    open(S+'/h_00bea250%s.cpp'%len(fl),'w').write(fs[R[0][1]])
