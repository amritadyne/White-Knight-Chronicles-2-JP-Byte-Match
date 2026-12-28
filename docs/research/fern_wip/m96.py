from k3 import *
import os,swd
S=os.environ['S']
print('-----')
fs=[]
for n,m,o,c in itertools.product((1,2),range(4),range(3),range(3)):
    mm={0:'struct Mb : Ref<1> { ~Mb() { fn_0052f048(this); } };',1:'struct Mb { Ref<1> r; ~Mb() { fn_0052f048(this); } };',2:'struct Mb { Ref<1> r; void cl() { fn_0052f048(this); } ~Mb() { cl(); } };',3:'struct Mb : Ref<1> { void cl() { fn_0052f048(this); } ~Mb() { cl(); } };'}[m].replace('1>','%d>'%n)
    cc={0:'if (h != -1) { fn_00035ad4(h); h = -1; }',1:'close();',2:'{ if (h != -1) fn_00035ad4(h); h = -1; }'}[c]
    x='#include "wkc2_ref.h"\nextern "C" { void fn_00035ad4(u32) TH; void fn_0052f048(void*); }\n'+mm+'\nstruct Bs { virtual ~Bs() __asm__("fn_005195c8"); char q[60]; };\nstruct @ : Bs { %s void close() { if (h != -1) { fn_00035ad4(h); h = -1; } } virtual ~@(); };\n@::~@() { %s }\n'%(['Mb m; char z[60]; int h;','Mb m; char z[56]; int a; int h;','Mb m; int z[15]; int h;'][o],cc)
    for th in ('','throw()'): fs.append(W+x.replace('TH',th).replace('@','slot_00c2cab8'))
T=bat.target('00c2cab8'); best=(9999,0)
for k,f in enumerate(fs):
  for sy in ('_ZN13slot_00c2cab8D1Ev',):
    q=compf(sy,k,f,['-O2'])
    if q=='x': print(swd.ERR[-1][-300:]); continue
    best=min(best,(bat.sc(T,q[1]),k,len(q[1]),sy))
print(best); open(S+'/h_00c2cab8.cpp','w').write(fs[best[1]])
