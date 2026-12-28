from k3 import *
import os,swd
S=os.environ['S']
print('-----')
T=bat.target('00bea250')
fs=[];nm=[]
Z=['x = 0; y = 0; z = 0; w = 0;','x = y = z = w = 0;','w = z = y = x = 0;','y = 0; z = 0; w = 0; x = 0;','y = 0; x = 0; z = 0; w = 0;','y = z = w = 0; x = 0;','x = 0; w = z = y = 0;']
TY=['void* x; u32 y, z, w;','u32 x, y, z, w;','u32 x; void* y; void* z; void* w;','char* x; u32 y; int z; u32 w;']
for z1,z2,m,t,o in itertools.product(range(7),range(7),range(6),range(4),range(2)):
    N='void* x; u32 y, z, w;' if t<2 else 'u32 x, y, z, w;'
    W2='void* x; u32 y, z, w;' if t%2 else 'u32 x, y, z, w;'
    mm=['struct V { W2 void c() { Z2 } };\nstruct M { N ~M() { Z1 V* v = (V*)this; v->c(); } };','struct V { W2 ~V() { Z2 } };\nstruct M : V { N2 ~M() { M0* m = (M0*)this; m->c(); } };','struct M { N void c() { Z1 } ~M() { c(); M* q = (M*)(u32)this; q->c2(); } void c2() { Z2 } };','struct V { W2 ~V() { Z2 } };\nstruct M { union { char p[16]; }; ~M() { M0* m = (M0*)this; m->c(); V* v = (V*)this; v->~V(); } };','struct V { W2 void c() { Z2 } };\nstruct M { N void c() { Z1 } ~M() { c(); ((V*)this)->c(); } };','struct V { W2 void c() { Z2 } };\nstruct M { u32 p[4]; ~M() { M0* m = (M0*)p; m->c(); ((V*)p)->c(); } };'][m]
    mm='struct M0 { N void c() { Z1 } };\n'.replace('N ',N+' ')+mm.replace('N2 ','').replace('N ',N+' ').replace('W2',W2)
    mm=mm.replace('Z1',Z[z1]).replace('Z2',Z[z2])
    cl=['struct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct @ : Bs { M a, b, c, d, e, f; virtual ~@(); };','struct Bs { virtual ~Bs() __asm__("fn_00085244"); u32 q[9]; };\nstruct Bt : Bs { virtual ~Bt() { } };\nstruct @ : Bt { M a, b, c, d, e, f; virtual ~@(); };'][o]
    fs.append(W+(mm+'\n'+cl+'\n@::~@() { }\n').replace('@','tab_00bea250')); nm.append((z1,z2,m,t,o))
def g(t):
    q=compf('_ZN12tab_00bea250D1Ev',t[0],t[1],fl)
    return (bat.sc(T,q[1]),t[0],len(q[1])) if q!='x' else (9999,t[0])
for fl in (['-O2'],['-O2','-fno-strict-aliasing']):
    R=sorted(ThreadPool(4).map(g,list(enumerate(fs)))); print(R[:5],[nm[r[1]] for r in R[:4]]); print(swd.ERR[:1])
    open(S+'/h_00bea250%s.cpp'%len(fl),'w').write(fs[R[0][1]])
