from k3 import *
import os,swd
S=os.environ['S']
print('-----')
fs=[]
CL='void close() { if (h != -1) { fn_00035ad4(h); h = -1; } }'
for m,c,d,t in itertools.product(range(4),range(4),range(4),('int h','u32 h')):
    mm={0:'struct Mb : Ref<1> { char z[60]; HH; CL ~Mb() { fn_0052f048(this); } };',1:'struct Mb { Ref<1> r; char z[60]; HH; CL ~Mb() { fn_0052f048(this); } };',2:'struct Mc : Ref<1> { char z[60]; HH; CL ~Mc() { fn_0052f048(this); } };\nstruct Mb : Mc { ~Mb() { } };',3:'struct Mc { Ref<1> r; ~Mc() { fn_0052f048(this); } };\nstruct Mb : Mc { char z[60]; HH; CL };'}[m]
    cl={0:CL,1:'bool ok() const { return h != -1; } void close() { if (ok()) { fn_00035ad4(h); h = -1; } }',2:'void close() { if (h == -1) return; fn_00035ad4(h); h = -1; }',3:'void rst() { h = -1; } int get() const { return h; } void close() { if (get() != -1) { fn_00035ad4(get()); rst(); } }'}[c]
    dd={0:'m.close();',1:'Mb* q = &m; q->close();',2:'Mb& q = m; if (q.h != -1) { fn_00035ad4(q.h); q.h = -1; }',3:'cl();'}[d]
    x='#include "wkc2_ref.h"\nextern "C" { void fn_00035ad4(u32) throw(); void fn_0052f048(void*); }\n'+mm.replace('CL',cl).replace('HH',t)+'\nstruct Bs { virtual ~Bs() __asm__("fn_005195c8"); char q[60]; };\nstruct @ : Bs { Mb m; void cl() { m.close(); } virtual ~@(); };\n@::~@() { %s }\n'%dd
    fs.append(W+x.replace('@','slot_00c2cab8'))
T=bat.target('00c2cab8'); best=(9999,0)
for k,f in enumerate(fs):
    sy='_ZN13slot_00c2cab8D1Ev'
    q=compf(sy,k,f,['-O2'])
    if q=='x': print(swd.ERR[-1][-300:]); continue
    best=min(best,(bat.sc(T,q[1]),k,len(q[1]),sy))
print(best); open(S+'/h_00c2cab8.cpp','w').write(fs[best[1]])
