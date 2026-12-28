from bd1 import *
def lay(k,pre,mid,top,hold=0):
    # pre: empty layers under the clearing class, mid: between it and the outer one, top: above
    s=''; b='OList<It<%d> >'%k
    for i in range(pre): s+='struct P%d_%d : %s { };\n'%(k,i,b); b='P%d_%d'%(k,i)
    cl=['this->clear();','clr();'][hold]; ex=' void clr() { this->clear(); }' if hold else ''
    s+='struct A%d : %s { virtual void a0();%s virtual ~A%d() { %s } };\n'%(k,b,ex,k,cl); b='A%d'%k
    for i in range(mid): s+='struct K%d_%d : %s { };\n'%(k,i,b); b='K%d_%d'%(k,i)
    s+='struct Q%d : %s { virtual void b0(); virtual ~Q%d() { } };\n'%(k,b,k); b='Q%d'%k
    for i in range(top): s+='struct T%d_%d : %s { };\n'%(k,i,b); b='T%d_%d'%(k,i)
    return s+'typedef %s B%d;\n'%(b,k)
XS=['struct X { B0 a; Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n','struct X : B0 { Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->X::~X(); }\n']
Y=[];lab=[]
for p,m,t,ho,xi in itertools.product(range(3),range(4),range(3),(0,1),(0,1)):
    Y.append(P0+lay(0,p,m,t,ho)+lay(1,0,1,0)+lay(2,0,1,0)+XS[xi]); lab.append((p,m,t,ho,xi))
R=go('00bd12d0',Y); print(lab[R[1]]); open(S+'/bd5.cpp','w').write(h+'typedef OList<OItem> L; typedef OItem I;\n'+R[2].replace('@','fn_00bd12d0'))
