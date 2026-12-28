exec(open(__import__('os').environ['S']+'/bd5.py').read().split('Y=[];lab')[0])
P0=P0.replace('struct Mb { char b[56]; ~Mb() __asm__("fn_000886a8"); };\n','extern "C" void fn_000886a8(void*);\nextern "C" void fn_00088658(void*, const char*);\nextern "C" void fn_00082384(void*, const char*);\nstruct E0 { ~E0() { } };\nstruct Mb : E0 { char b[56]; Mb(const char* s) { fn_00088658(this, s); } ~Mb() { fn_000886a8(this); } };\n')
IN=[': first(0), last(0), cnt(0), cap(0) { }','{ first = 0; last = 0; cnt = 0; cap = 0; }','{ cap = 0; first = 0; last = 0; cnt = 0; }','{ cnt = 0; cap = 0; first = 0; last = 0; }','{ last = 0; first = 0; cap = 0; cnt = 0; }','{ cap = 0; cnt = 0; last = 0; first = 0; }','{ first = last = 0; cnt = cap = 0; }']
X0='struct X { B0 a; Mb m; B1 c; B2 d; u32 e; u8 f; X(); ~X() { fn_000845a8(this); } };\n%s\n'
CT=['X::X() : m("uskCStack") { f = 0; fn_00082384(this, "uskCMemory"); } ','X::X() : m("uskCStack"), f(0) { fn_00082384(this, "uskCMemory"); } ']
T=bat.target('00bd07bc'); Y=[];lab=[]
import re
OR=['first = 0; last = 0; cnt = 0; cap = 0;','cap = 0; cnt = 0; first = 0; last = 0;','cnt = 0; cap = 0; first = 0; last = 0;','last = 0; first = 0; cap = 0; cnt = 0;','cap = 0; cnt = 0; last = 0; first = 0;','first = last = 0; cnt = cap = 0;','cap = cnt = 0; last = first = 0;','cnt = cap = 0; first = last = 0;','cap = 0; first = 0; last = 0; cnt = 0;']
XF=['struct D3 : B2 { u32 e; u8 f; D3() : f(0) { @ } };\nstruct X { B0 a; Mb m; B1 c; D3 d; X(); ~X() { fn_000845a8(this); } };\nX::X() : m("uskCStack") { fn_00082384(this, "uskCMemory"); }\n',
'struct D3 : B2 { u32 e; u8 f; D3() { f = 0; @ } };\nstruct X { B0 a; Mb m; B1 c; D3 d; X(); ~X() { fn_000845a8(this); } };\nX::X() : m("uskCStack") { fn_00082384(this, "uskCMemory"); }\n',
'struct X { B0 a; Mb m; B1 c; B2 d; u32 e; u8 f; X(); ~X() { fn_000845a8(this); } };\nX::X() : m("uskCStack"), f(0) { d.zero(); fn_00082384(this, "uskCMemory"); }\n',
'struct X { B0 a; Mb m; B1 c; B2 d; u32 e; u8 f; X(); ~X() { fn_000845a8(this); } };\nX::X() : m("uskCStack") { f = 0; d.zero(); fn_00082384(this, "uskCMemory"); }\n',
'struct X { B0 a; Mb m; B1 c; B2 d; u32 e; u8 f; X(); ~X() { fn_000845a8(this); } };\nX::X() : m("uskCStack") { d.zero(); f = 0; fn_00082384(this, "uskCMemory"); }\n']
for i1,i2 in itertools.product(range(9),range(9)):
    h2=h.replace('    void check()','    void zero() { %s }\n    OList() { %s }\n    void check()'%(OR[i2],OR[i1]),1)
    for x in range(len(XF)):
        body=lay(0,0,1,0)+lay(1,0,1,0)+lay(2,0,1,0); zz='this->zero();'
        body=re.sub(r'struct Q(\d) : (\w+) \{',lambda m:m[0]+(' Q%s() { %s }'%(m[1],zz) if m[1]!='2' else ''),body)
        Y.append(h2+'typedef OList<OItem> L; typedef OItem I;\n'+P0+body+XF[x].replace('@',zz)); lab.append((i1,i2,x))
def f(t):
    n,z=t; r=compf('_ZN1XC1Ev',n,z,['-O2']); return (bat.sc(T,r[1]),len(r[1]),lab[n],z) if r!='x' else (9999,0,lab[n],ERR[-1][-200:])
R=sorted(ThreadPool(4).map(f,list(enumerate(Y)))); print([x[:3] for x in R[:8]],R[-1][3][-200:] if R[-1][0]==9999 else ''); open(S+'/bc2.cpp','w').write(R[0][3])
import difflib
r=compf('_ZN1XC1Ev',1,R[0][3],['-O2'])[1]
for l in list(difflib.unified_diff(T,r,lineterm='',n=1))[:70]: print('  ',l)
