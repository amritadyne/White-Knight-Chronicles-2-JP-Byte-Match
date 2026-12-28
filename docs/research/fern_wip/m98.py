from k3 import *
import os,swd
S=os.environ['S']
print('-----')
fs=[]
for d,t,c in itertools.product(range(5),('int h','u32 h'),range(3)):
    dd=['if (h != -1) { fn_00035ad4(h); h = -1; } fn_0052f048(&r);','close(); fn_0052f048(&r);','close(); r.cl();','cl2();','if (h != -1) { fn_00035ad4(h); h = -1; } r.cl();'][d]
    x='#include "wkc2_ref.h"\nextern "C" { void fn_00035ad4(u32); void fn_0052f048(void*); }\nstruct Mb : Ref<1> { void cl() { fn_0052f048(this); } };\nstruct Bs { virtual ~Bs() __asm__("fn_005195c8"); char q[60]; };\nstruct @ : Bs { Mb r; char z[60]; HH; void close() { if (h != -1) { fn_00035ad4(h); h = -1; } } void cl2() { close(); fn_0052f048(&r); } virtual ~@(); };\n@::~@() { %s }\n'.replace('HH',t)%dd
    if c==1: x=x.replace('struct Mb : Ref<1> {','struct Mb { Ref<1> r;')
    if c==2: x=x.replace('Mb r; char z[60];','Ref<1> r; char z[60];').replace('r.cl();','fn_0052f048(&r);')
    fs.append(W+x.replace('@','slot_00c2cab8').replace('Mb','Mb_00c2cab8').replace('Bs','Bs_00c2cab8'))
T=bat.target('00c2cab8'); best=(9999,0)
for k,f in enumerate(fs):
    sy='_ZN13slot_00c2cab8D1Ev'
    q=compf(sy,k,f,['-O2'])
    if q=='x': print(swd.ERR[-1][-300:]); continue
    best=min(best,(bat.sc(T,q[1]),k,len(q[1]),sy))
print(best); open(S+'/h_00c2cab8.cpp','w').write(fs[best[1]])
if best[0]==0: open(S+'/q3/sg_00c2cab8.cpp','w').write('// Destructor of an object with a handle and a shared block.\n'+fs[best[1]]); open(S+'/qs4.txt','a').write('00c2cab8 ._ZN13slot_00c2cab8D1Ev\n00c2cab8 ._ZN13slot_00c2cab8D2Ev\n')
