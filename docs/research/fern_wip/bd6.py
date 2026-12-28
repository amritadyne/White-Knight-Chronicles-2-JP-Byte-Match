exec(open(__import__('os').environ['S']+'/bd5.py').read().split('Y=[];lab')[0])
ob='struct Mb { char b[56]; ~Mb() __asm__("fn_000886a8"); };\n'; assert ob in P0
MB=[ob,'extern "C" void fn_000886a8(void*);\nstruct Mb { char b[56]; ~Mb() { fn_000886a8(this); } };\n',
'struct Mi { char b[56]; ~Mi() __asm__("fn_000886a8"); };\nstruct Mb { Mi i; ~Mb() { } };\n','struct Mi { char b[56]; ~Mi() __asm__("fn_000886a8"); };\nstruct Mb : Mi { ~Mb() { } };\n',
'struct Mi { char b[56]; ~Mi() __asm__("fn_000886a8"); };\nstruct Mb { Mi i; };\n',
'struct E0 { ~E0() { } };\nstruct Mb : E0 { char b[56]; ~Mb() { fn_000886a8(this); } };\n'.replace('struct E0','extern "C" void fn_000886a8(void*);\nstruct E0',1),
'extern "C" void fn_000886a8(void*);\nstruct Mb { char b[56]; ~Mb() { if (this) fn_000886a8(this); } };\n',
'extern "C" void fn_000886a8(void*);\nstruct Mb { char b[56]; ~Mb() { try { fn_000886a8(this); } catch (...) { throw; } } };\n',
'extern "C" void fn_000886a8(void*) throw();\nstruct Mb { char b[56]; ~Mb() { fn_000886a8(this); } };\n','struct Mb { char b[56]; ~Mb() throw() __asm__("fn_000886a8"); };\n']
XS+=['struct X { B0 a; Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->c.~B1(); }\n'][:0]
XS+=['struct Y { B0 a; Mb m; ~Y() { } };\nstruct X : Y { B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n',
'struct Y { B0 a; Mb m; B1 c; B2 d; ~Y() { } };\nstruct X : Y { ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n',
'struct Y : B0 { Mb m; ~Y() { } };\nstruct X : Y { B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->X::~X(); }\n',
'struct Y { B0 a; ~Y() { } };\nstruct Z { Y y; Mb m; ~Z() { } };\nstruct X { Z z; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n']
Y=[];lab=[]
for mi,m,xi in itertools.product(range(len(MB)),(1,2,3),range(len(XS))):
    Y.append(P0.replace(ob,MB[mi])+lay(0,0,m,0)+lay(1,0,1,0)+lay(2,0,1,0)+XS[xi]); lab.append((mi,m,xi))
R=go('00bd12d0',Y); print(lab[R[1]]); open(S+'/bd6.cpp','w').write(h+'typedef OList<OItem> L; typedef OItem I;\n'+R[2].replace('@','fn_00bd12d0'))
