from bd1 import *
W=['*(void***)this = %s;','OListBase* q = this; *(void***)q = %s;','*(void**)this = %s;','void** q = (void**)this; *q = (void*)%s;','*(void***)(u32)this = %s;','setv(this, %s);']
SV='static inline void setv(void* p, void** x) { *(void***)p = x; }\n'
HD=['struct A%d : OList<It<%d> > { ~A%d() { @A this->clear(); } };\nstruct B%d : A%d { ~B%d() { @B } };\n',
'struct N%d : OList<It<%d> > { ~N%d() { this->clear(); } };\nstruct A%d : N%d { ~A%d() { @A } };\nstruct B%d : A%d { ~B%d() { @B } };\n',
'struct A%d : OList<It<%d> > { ~A%d() { @A this->clear(); } };\nstruct K%d : A%d { };\nstruct B%d : K%d { ~B%d() { @B } };\n',
'struct A%d : OList<It<%d> > { virtual void a0(); virtual ~A%d() { this->clear(); } };\nstruct K%d : A%d { };\nstruct B%d : K%d { virtual void b0(); virtual ~B%d() { } };\n',
'struct A%d : OList<It<%d> > { virtual void a0(); virtual ~A%d() { this->clear(); } };\nstruct K%d : A%d { virtual void k0(); };\nstruct B%d : K%d { virtual void b0(); virtual ~B%d() { } };\n',
'struct N%d : OList<It<%d> > { virtual void n0(); virtual ~N%d() { this->clear(); } };\nstruct A%d : N%d { virtual void a0(); };\nstruct B%d : A%d { virtual void b0(); virtual ~B%d() { } };\n']
Y=[];lab=[]
for hi,hd in enumerate(HD):
  n=hd.count('%d')
  for wa,wb in itertools.product(range(6),range(6)):
    if '@A' not in hd and (wa or wb): continue
    c=SV
    for k,(b,a) in enumerate(VT): c+=(hd%((k,)*n)).replace('@A',W[wa]%('g_'+a)).replace('@B',W[wb]%('g_'+b))
    for x in ('struct X { B0 a; Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->~X(); }\n','struct X : B0 { Mb m; B1 c; B2 d; ~X() { fn_000845a8(this); } };\nextern "C" void @(X* x) { x->X::~X(); }\n'):
        Y.append(P0+c+x); lab.append((hi,wa,wb,x[7:12]))
R=go('00bd12d0',Y,D=1); print(lab[R[1]]); open(S+'/bd2.cpp','w').write(h+'typedef OList<OItem> L; typedef OItem I;\n'+R[2].replace('@','fn_00bd12d0'))
