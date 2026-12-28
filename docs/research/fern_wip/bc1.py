exec(open(__import__('os').environ['S']+'/bd5.py').read().split('Y=[];lab')[0])
P0=P0.replace('struct Mb { char b[56]; ~Mb() __asm__("fn_000886a8"); };\n','extern "C" void fn_000886a8(void*);\nextern "C" void fn_00088658(void*, const char*);\nextern "C" void fn_00082384(void*, const char*);\nstruct E0 { ~E0() { } };\nstruct Mb : E0 { char b[56]; Mb(const char* s) { fn_00088658(this, s); } ~Mb() { fn_000886a8(this); } };\n')
IN=[': first(0), last(0), cnt(0), cap(0) { }','{ first = 0; last = 0; cnt = 0; cap = 0; }','{ cap = 0; first = 0; last = 0; cnt = 0; }','{ cnt = 0; cap = 0; first = 0; last = 0; }','{ last = 0; first = 0; cap = 0; cnt = 0; }','{ cap = 0; cnt = 0; last = 0; first = 0; }','{ first = last = 0; cnt = cap = 0; }']
X0='struct X { B0 a; Mb m; B1 c; B2 d; u32 e; u8 f; %s~X() { fn_000845a8(this); } };\nextern "C" X* @(X* x) { return new (x) X; }\n'
CT=['X() : m("uskCStack") { f = 0; fn_00082384(this, "uskCMemory"); } ','X() : m("uskCStack"), f(0) { fn_00082384(this, "uskCMemory"); } ']
NW='inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\n'
Y=[];lab=[]; hs=[]
for ii,ini in enumerate(IN):
    h2=h.replace('    void check()','    OList() %s\n    void check()'%ini,1)
    for m,mm,ci,rv in itertools.product((0,1,2),(1,0),range(2),(0,1)):
        x=X0%CT[ci]
        if rv: x=x.replace('extern "C" X* @(X* x) { return new (x) X; }','extern "C" void @(X* x) { new (x) X; }')
        Y.append((h2,NW+P0+lay(0,0,m,0)+lay(1,0,mm,0)+lay(2,0,mm,0)+x)); lab.append((ii,m,mm,ci,rv))
R=go('00bd07bc',Y,D=1); print(lab[R[1]],ERR[:1]); open(S+'/bc1.cpp','w').write(R[2][0]+'typedef OList<OItem> L; typedef OItem I;\n'+R[2][1].replace('@','fn_00bd07bc'))
