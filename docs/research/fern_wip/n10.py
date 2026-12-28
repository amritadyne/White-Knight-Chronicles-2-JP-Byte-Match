from k3 import *
import os,swd
S=os.environ['S']
print('-----')
T=bat.target('00bea250')
fs=[];nm=[]
Z=['x = 0; y = 0; z = 0; w = 0;','x = y = z = w = 0;','w = z = y = x = 0;','y = 0; z = 0; w = 0; x = 0;','y = 0; x = 0; z = 0; w = 0;','y = z = w = 0; x = 0;','x = 0; w = z = y = 0;']
TY=['void* x; u32 y, z, w;','u32 x, y, z, w;','u32 x; void* y; void* z; void* w;','char* x; u32 y; int z; u32 w;']
for z1,z2,m,t,o in itertools.product(range(7),range(7),range(6),range(4),range(2)):
    if m>2: continue
    DT=['M a, b, c, d, e, f;|','M m[6];|m[5].in(); m[4].in(); m[3].in(); m[2].in(); m[1].in(); m[0].in();','G g;|','G g;|g.k();'][t]
    dd='~M() { in(); }' if t in(0,2) and 1 else ''
    mm=['struct V { W2 void zero() { Z2 } };\nstruct M { W2 void in() { Z1 rst(); } void rst() { V* v = (V*)this; v->zero(); } DD };','struct V { W2 void zero() { Z2 } V() { } ~V() { zero(); } };\nstruct M : V { void in() { Z1 V::zero(); } DD };','struct V { W2 void zero() { Z2 } };\nstruct M { W2 void in() { zz(this); rst(); } static void zz(M* q) { q->z1(); } void z1() { Z1 } void rst() { V* v = (V*)this; v->zero(); } DD };'][m]
    mm+='\nstruct G { M a, b, c, d, e, f; void k() { f.in(); e.in(); d.in(); c.in(); b.in(); a.in(); } };'
    mm=mm.replace('DD',dd).replace('W2','u32 x, y, z, w;').replace('Z1',Z[z1]).replace('Z2',Z[z2])
    mem,bd=DT.split('|')
    cl=['struct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct @ : Bs { MEM virtual ~@(); };','struct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct @ : Bs { MEM void cl() { BD } virtual ~@(); };'][o].replace('MEM',mem).replace('BD',bd)
    fs.append(W+(mm+'\n'+cl+'\n@::~@() { %s }\n'%(bd if o==0 else 'cl();')).replace('@','tab_00bea250')); nm.append((z1,z2,m,t,o))
def g(t):
    q=compf('_ZN12tab_00bea250D1Ev',t[0],t[1],fl)
    return (bat.sc(T,q[1]),t[0],len(q[1])) if q!='x' else (9999,t[0])
for fl in (['-O2'],['-O2','-fno-strict-aliasing']):
    R=sorted(ThreadPool(4).map(g,list(enumerate(fs)))); print(R[:5],[nm[r[1]] for r in R[:4]]); print(swd.ERR[:1])
    open(S+'/h_00bea250%s.cpp'%len(fl),'w').write(fs[R[0][1]])
