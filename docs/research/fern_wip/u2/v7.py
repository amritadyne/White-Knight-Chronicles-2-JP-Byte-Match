import sys,os;sys.argv=['x','1','1']
exec(open(os.environ['S']+'/u2/v5.py').read().split('P=ThreadPool')[0])
c=dict(B0)
VV={'00c30a08':['struct %s { u16 a[2]; };','struct %s { short a[2]; };','struct S1 { u16 a; }; struct %s { S1 x, y; };','struct %s { u16 a[1]; short b[1]; };','struct %s { short a[1]; u16 b[1]; };','struct %s { u16 a, b; };','struct %s { short a, b; };','struct %s { u16 a[1], b; };','struct %s { u16 a; u16 b[1]; };','struct S0 { u16 a; }; struct %s : S0 { u16 b; };','struct S0 { u16 a[1]; }; struct %s : S0 { u16 b[1]; };','struct %s { char16 a[2]; };'],
'00c32b8c':['struct %s { u8 a[2]; u16 c; };','struct %s { u8 a[2]; u16 c[1]; };','struct %s { char a[2]; u16 c; };','struct %s { u8 a[1], b[1]; u16 c[1]; };','struct %s { u8 a, b[1]; u16 c; };','struct %s { u8 a[1], b; u16 c; };','struct %s { u8 a, b; u16 c[1]; };','struct %s { bool a, b; u16 c; };','struct %s { char a, b; short c; };','struct S0 { u8 a[2]; }; struct %s : S0 { u16 c; };','struct S0 { u8 a, b; }; struct %s { S0 s; u16 c; };','struct S0 { u8 a[2]; }; struct %s { S0 s; u16 c; };','struct S0 { u8 a[2]; }; struct %s { S0 s; u16 c[1]; };']}
def g(t):
    i,(a,k,s)=t; r=compf('8insert_nE',i,s,['-O2']); return a,k,bat.sc(T[a],r[1]) if r!='x' else 999
J=[(a,k,src(c,a,v)) for a in VV for k,v in enumerate(VV[a])]
R=ThreadPool(4).map(g,list(enumerate(J)))
for a in VV: print(a,[x[2] for x in R if x[0]==a])
