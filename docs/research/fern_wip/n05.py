from k3 import *
import os,swd
S=os.environ['S']
print('-----')
T=bat.target('00bea250')
fs=[];nm=[]
VC={'a':'struct V { u32 x, y, z, w; V() { ZZ } };'}
for z1,z2,m,o,b in itertools.product(range(5),range(5),range(5),range(3),range(3)):
    Z=['x = 0; y = 0; z = 0; w = 0;','x = y = z = w = 0;','w = z = y = x = 0;','y = 0; z = 0; w = 0; x = 0;','y = 0; x = 0; z = 0; w = 0;']
    V='struct V { u32 x, y, z, w; V() { %s } void set() { %s } void zero() { %s } };'%(['',Z[0]][0],Z[z1],Z[z2])
    mm=['struct M { V v; M() { v.set(); v.zero(); } };','struct M : V { M() { set(); zero(); } };','struct M { V v; M() { v.set(); cl(); } void cl() { v.zero(); } };','struct M { u32 x, y, z, w; M() { %s rst(); } void rst() { V* v = (V*)this; v->zero(); } };'%Z[z1],'struct M { u32 x, y, z, w; M() { %s rst(this); } static void rst(M* q) { q->z2(); } void z2() { %s } };'%(Z[z1],Z[z2])][m]
    cl=['struct Bs { virtual ~Bs(); u32 q[9]; M m[6]; Bs() { } };\nstruct @ : Bs { virtual ~@(); @(); };','struct Bs { virtual ~Bs(); u32 q[9]; M a, b, c, d, e, f; Bs() { } };\nstruct @ : Bs { virtual ~@(); @(); };','struct Bs { virtual ~Bs(); u32 q[9]; Bs() { } };\nstruct @ : Bs { M a, b, c, d, e, f; virtual ~@(); @(); };'][o]
    fs.append(W+('extern "C" void fn_00085244(void*);\n'+V+'\n'+mm+'\n'+cl+'\n@::@() { %s }\n'%['fn_00085244(this);','',''][b]).replace('@','tab_00bea250')); nm.append((z1,z2,m,o,b))
    if b: fs.pop(); nm.pop()
def g(t):
    q=compf('_ZN12tab_00bea250C1Ev',t[0],t[1],['-O2'])
    return (bat.sc(T,q[1]),t[0],len(q[1])) if q!='x' else (9999,t[0])
R=sorted(ThreadPool(4).map(g,list(enumerate(fs)))); print(R[:5],[nm[r[1]] for r in R[:4]]); print(swd.ERR[:1])
open(S+'/h_00bea250.cpp','w').write(fs[R[0][1]])
