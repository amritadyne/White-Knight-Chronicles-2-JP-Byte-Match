from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
X='''extern "C" { void fn_00bc3740(void*); void fn_00bc3490(PA, PB); }
struct Ar { NN n; char* p; ~Ar() { @A } };
template <class K> struct H { K* p; ~H() { @H } };
BB
struct @ { char c[20]; Ar a; char d[16]; H<int> h; M1 x; M2 y; ~@(); };
@::~@() { }
'''
A=['if (p && n) fn_00bc3490(p, n); n = 0; p = 0;','if (p) { if (n) fn_00bc3490(p, n); } n = 0; p = 0;']
HH=['if (p) { fn_00bc3740(p); p = 0; }','if (p) fn_00bc3740(p); p = 0;']
# 48: vt576b8, 52: vt57698 ; 56: vt 57678->?, 64: vt 666d8 -> 57658?
VV=['struct V1 { virtual void k1(); VI ~V1() { } };\nstruct V2 { virtual void k2(); VI ~V2() { } };\nstruct M1 : V1, V2 { H<char> q; VI ~M1() { } };\nstruct M2 { }; ']
BB=[]
for vi,e,o,nst in itertools.product(('','virtual'),('','E'),(0,1,2),(0,1)):
    B0='struct V%d { virtual void k%d(); VI ~V%d() { } };\n'
    t=''.join(B0%(i,i,i) for i in (1,2,3,4))
    b4='V4' if o!=1 else 'V3'
    N3='struct N3 : V3 { char* q; VI ~N3() { @Q } };\n'; N4='struct N4 : %s { short* q; VI ~N4() { @Q } };\n'%b4
    m1='struct M1 : V1, V2 { VI ~M1() { } };\n' if o==2 else 'struct M1 { V1 a; V2 b; %s };\n'%('~M1() { }' if e else '')
    t+=m1+N3+N4+('struct M2 { N3 a; N4 b; };' if not nst else 'struct M2 { N3 a; N4 b; ~M2() { } };')
    BB.append(t.replace('VI',vi))
for a,h,b,(pa,pb),nn in itertools.product(A,HH,BB,(('void*','u32'),('void*','int')),('u32',)):
    aa=a if pb!='void*' else a.replace('(p, n)','(p, (void*)n)')
    fs.append(W+X.replace('PA',pa).replace('PB',pb).replace('BB',b).replace('@A',aa).replace('@H',h).replace('@Q',h.replace('p','q').replace('fq','fp')).replace('NN',nn))
n='obj_00c1691c'
r=go('00c1691c',[x.replace('@',n) for x in fs],D=60,sym='_ZN12obj_00c1691cD1Ev',out=S+'/h_00c1691c.cpp')
