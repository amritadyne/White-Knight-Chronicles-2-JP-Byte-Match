import re
src=open(__import__('os').environ['S']+'/bd2.py').read(); src=src[:src.index('Y=[];lab')]; exec(src)
HD+=['struct A%d : OList<It<%d> > { virtual void a0(); virtual ~A%d() { this->clear(); } };\nstruct B%d : A%d { virtual void b0(); virtual ~B%d() { } };\n',
'struct N%d : OList<It<%d> > { virtual void n0(); virtual ~N%d() { this->clear(); } };\nstruct A%d : N%d { };\nstruct K%d : A%d { };\nstruct B%d : K%d { virtual void b0(); virtual ~B%d() { } };\n',
'struct A%d : OList<It<%d> > { virtual void a0(); virtual ~A%d() { this->clear(); } };\nstruct K%d : A%d { virtual ~K%d() { } };\nstruct B%d : K%d { virtual void b0(); virtual ~B%d() { } };\n']
HD+=[HD[1].replace('@A','*(void***)this = %s;').replace('@B','*(void***)this = %s;')]
Y=[];lab=[]
def one(hi,k):
    b,a=VT[k]; hd=HD[hi]; x=hd.replace('*(void***)this = %s;','@W'); n=x.count('%d'); x=x%((k,)*n)
    return x.replace('@A','*(void***)this = g_%s;'%a).replace('@B','*(void***)this = g_%s;'%b).replace('@W','*(void***)this = g_%s;'%a,1).replace('@W','*(void***)this = g_%s;'%b)
XS=['struct X { B0 a; Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n','struct X : B0 { Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->X::~X(); }\n',
'struct Y { B0 a; ~Y() { } }; struct X : Y { Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n',
'struct Y { B0 a; Mb m; }; struct X : Y { B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n',
'struct Y : B0 { }; struct X : Y { Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->X::~X(); }\n',
'struct X { B0 a; Mb m; B1 c; B2 d; ~X() { clr(); } void clr() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n',
'struct X { B0 a; Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->a.has(0); x->~X(); }\n']
for h0,h1,xi in itertools.product(range(len(HD)),(3,4),range(len(XS))):
    Y.append(P0+SV+one(h0,0)+one(h1,1)+one(h1,2)+XS[xi]); lab.append((h0,h1,xi))
R=go('00bd12d0',Y); print(lab[R[1]]); open(S+'/bd3.cpp','w').write(h+'typedef OList<OItem> L; typedef OItem I;\n'+R[2].replace('@','fn_00bd12d0'))
