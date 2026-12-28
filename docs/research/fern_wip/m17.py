from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
X='''extern "C" { void fn_00bc3740(void*); void fn_00bc3490(void*, u32); }
struct Ar { AF ~Ar() { @A } };
template <class K> struct H { K* p; ~H() { @H } };
BB
@::~@() { }
'''
A=['if (p && n) fn_00bc3490(p, n); n = 0; p = 0;','if (p) { if (n) fn_00bc3490(p, n); } n = 0; p = 0;']
HH=['if (p) { fn_00bc3740(p); p = 0; }','if (p) fn_00bc3740(p); p = 0;']
BB=[]
for vi,o,ds,mm in itertools.product(('','virtual'),(1,0),('',' ~@(); '),range(6)):
    B0='struct V%d { virtual void k%d(); VI ~V%d() { } };\n'
    t=''.join(B0%(i,i,i) for i in (1,2,3,4)); b4='V4' if o==0 else 'V3'
    N='struct N3 : V3 { H<char> q; VI ~N3() { } };\nstruct N4 : %s { H<short> q; VI ~N4() { } };\n'%b4
    if mm==0: t+=N+'struct @ { char c[20]; Ar a; char d[16]; H<int> h; V1 x; V2 y; N3 z; N4 w; ~@(); };'
    if mm==1: t+=N+'struct M1 : V1, V2 { VI ~M1() { } };\nstruct @ { char c[20]; Ar a; char d[16]; H<int> h; M1 x; N3 z; N4 w; ~@(); };'
    if mm==2: t+=N+'struct D { char c[20]; Ar a; char d[16]; H<int> h; ~D() { } };\nstruct @ : D, V1, V2, N3, N4 { ~@(); };'
    if mm==3: t+='struct @ { char c[20]; Ar a; char d[16]; H<int> h; V1 x; V2 y; V3 z; H<char> z1; %s w; H<short> w1; ~@(); };'%b4
    if mm==4: t+=N+'struct Vb { H<int> h; ~Vb() { } };\nstruct @ { char c[20]; Ar a; char d[16]; Vb h; V1 x; V2 y; N3 z; N4 w; ~@(); };'
    if mm==5: t+=N.replace('V3 {','V1 {').replace('V4 {','V1 {')+'struct @ { char c[20]; Ar a; char d[16]; H<int> h; V1 x; V2 y; N3 z; N4 w; ~@(); };'
    if ds: continue
    BB.append(t.replace('VI',vi))
for a,h,b,af in itertools.product(A,HH,BB,('u32 n; char* p;','int n; void* p;')):
    fs.append(W+X.replace('BB',b).replace('@A',a).replace('@H',h).replace('AF',af))
n='obj_00c1691c'
for fl in (['-O2'],['-O2','-fno-strict-aliasing']):
    r=go('00c1691c',[x.replace('@',n) for x in fs],D=60,fl=fl,sym='_ZN12obj_00c1691cD1Ev',out=S+'/h_00c1691c.cpp')
