import sys,os;AD=sys.argv[1];MODE=sys.argv[2:]
sys.argv=['x','1','1']
from vpd import *
B=dict((k,0) for k in AX);B.update(eval(os.environ.get('ST','0')) or {'ufn': 2, 'uc': 5, 'des': 1, 'fil': 2, 'cb': 2, 'grow': 3, 'mid': 2, 'site': 702, 'pwd': 3, 'old': 1, 'con': 1, 'd1': 1})
VV={'impl':'struct %s { u16 a, b; };','arr':'struct %s { u16 a[2]; };',
'cc':'struct %s { u16 a, b; %s(const %s& o) : a(o.a), b(o.b) {} };',
'ccc':'struct %s { u16 a, b; %s(const %s& o) : a(o.a), b(o.b) {} %s& operator=(const %s& o) { a = o.a; b = o.b; return *this; } };',
'set':'struct %s { u16 a, b; void set(const %s& o) { a = o.a; b = o.b; } %s(const %s& o) { set(o); } %s& operator=(const %s& o) { set(o); return *this; } };',
'pair':'template<class A, class Z> struct Pr { A a; Z b; Pr(const Pr& o) : a(o.a), b(o.b) {} }; struct %s : Pr<u16, u16> {};',
'mem':'struct U2 { u16 v; U2(const U2& o) : v(o.v) {} U2& operator=(const U2& o) { v = o.v; return *this; } }; struct %s { U2 a, b; };',
'vol':'struct %s { u16 a; short b; };',
'nm':'struct %s { u16 a, b; ~%s() {} };',
'ccd':'struct %s { u16 a, b; %s(const %s& o) : a(o.a), b(o.b) {} ~%s() {} };'}
T=bat.target(AD)
R=[]
def f(t):
    i,(k,v)=t; g=gen(AD,B,v); r=compf('8insert_nE',i+1,g,['-O2']); return (bat.sc(T,r[1]),len(r[1]),k,g) if r!='x' else (9999,0,k,ERR[-1][-200:])
R=sorted(ThreadPool(3).map(f,list(enumerate(VV.items()))))
print([x[:3] for x in R]); print([x[3] for x in R if x[0]==9999][:1]); open(S+'/vp_%s.cpp'%AD,'w').write(R[0][3])
