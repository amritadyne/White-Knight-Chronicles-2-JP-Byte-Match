from k3 import *
import os,swd
S=os.environ['S']
print('-----')
T=bat.target('00bea250')
fs=[];nm=[]
VC={'a':'struct V { u32 x, y, z, w; V() { ZZ } };'}
Z=['x = 0; y = 0; z = 0; w = 0;','x = y = z = w = 0;','w = z = y = x = 0;','y = 0; z = 0; w = 0; x = 0;','y = 0; x = 0; z = 0; w = 0;','y = z = w = 0; x = 0;','x = 0; w = z = y = 0;']
for z1,z2,m,o,a,b in itertools.product(range(7),range(7),range(6),range(4),('00bea250','00bea0d8'),(0,1)):
    V='struct V { u32 x, y, z, w; void set() { %s } void zero() { %s } };'%(Z[z1],Z[z2])
    mm=['struct M { V v; void in() { v.set(); v.zero(); } };','struct M : V { void in() { set(); zero(); } };','struct M { V v; void in() { v.set(); cl(); } void cl() { v.zero(); } };','struct M { u32 x, y, z, w; void in() { %s rst(); } void rst() { V* v = (V*)this; v->zero(); } };'%Z[z1],'struct M { u32 x, y, z, w; void in() { %s rst(this); } static void rst(M* q) { q->z2(); } void z2() { %s } };'%(Z[z1],Z[z2]),'struct M { u32 x, y, z, w; void z1() { %s } void z2() { %s } void in() { z1(); M& r = *this; r.z2(); } };'%(Z[z1],Z[z2])][m]
    ini=['for (int i = 5; i >= 0; --i) m[i].in();','m[5].in(); m[4].in(); m[3].in(); m[2].in(); m[1].in(); m[0].in();'][b]
    cl=['struct Bs { virtual ~Bs(); u32 q[9]; M m[6]; Bs() { %s } };\nstruct @ : Bs { virtual ~@(); @(); };'%ini,'struct Bs { virtual ~Bs(); u32 q[9]; M m[6]; void ini() { %s } Bs() { ini(); } };\nstruct @ : Bs { virtual ~@(); @(); };'%ini,'struct Bs { virtual ~Bs(); u32 q[9]; Bs() { } };\nstruct Bt : Bs { M m[6]; virtual ~Bt(); Bt() { %s } };\nstruct @ : Bt { virtual ~@(); @(); };'%ini,'struct M2 : M { M2() { in(); } };\nstruct Bs { virtual ~Bs(); u32 q[9]; M2 f, e, d, c, b, a; Bs() { } };\nstruct @ : Bs { virtual ~@(); @(); };'][o]
    if o==3 or a=='00bea0d8': continue
    fs.append(W+('extern "C" void fn_00085244(void*);\n'+V+'\n'+mm+'\n'+cl+'\n@::@() { fn_00085244(this); }\n').replace('@','tab_00bea250')); nm.append((z1,z2,m,o,b))
def g(t):
    q=compf('_ZN12tab_00bea250C1Ev',t[0],t[1],['-O2'])
    return (bat.sc(T,q[1]),t[0],len(q[1])) if q!='x' else (9999,t[0])
R=sorted(ThreadPool(4).map(g,list(enumerate(fs)))); print(R[:5],[nm[r[1]] for r in R[:4]]); print(swd.ERR[:1])
open(S+'/h_00bea250.cpp','w').write(fs[R[0][1]])
