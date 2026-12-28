import os,swd,bat
S=os.environ['S']; n=0
H='#include "wkc2_olist.h"\ntypedef OList<OItem> L; typedef OItem I;\n'
def w(a,body,note):
    global n; n+=1; s='// '+note+'\n'+H+body; q=swd.compf('fn_'+a,n,s,['-O2']); 
    if q=='x': print(a,'x',swd.ERR[-1:]); return
    v=bat.sc(bat.target(a),q[1]); print(a,v); open(S+('/gm/u2_%s.cpp'%a if v==0 else '/x5_%s.cpp'%a),'w').write(s+('// as .fn_%s %s\n'%(a,a) if v==0 else ''))
D='extern "C" void _ZdlPv(void*);\n'
def three(a,A,B,M,d): w(a,''.join('extern void* g_%s[];\n'%x for x in sorted({A,B,M}))+(D if d else '')+'struct A : L { ~A() { *(void***)this = g_%s; clear(); } };\nstruct M : A { ~M() { *(void***)this = g_%s; } };\nstruct B : M { ~B() { *(void***)this = g_%s; } };\nextern "C" void fn_%s(B* b) { b->B::~B();%s }\n'%(A,M,B,a,' _ZdlPv(b);' if d else ''),'Destructor of the counted list: takes every item out%s.'%(' and frees it' if d else ''))
def two(a,A,M,d): w(a,''.join('extern void* g_%s[];\n'%x for x in sorted({A,M}))+(D if d else '')+'struct A : L { ~A() { *(void***)this = g_%s; clear(); } };\nstruct M : A { ~M() { *(void***)this = g_%s; } };\nextern "C" void fn_%s(M* b) { b->M::~M();%s }\n'%(A,M,a,' _ZdlPv(b);' if d else ''),'Destructor of the counted list: takes every item out%s.'%(' and frees it' if d else ''))
def one(a,A,d): w(a,'extern void* g_%s[];\n'%A+(D if d else '')+'extern "C" void fn_%s(L* l) { *(void***)l = g_%s; l->clear();%s }\n'%(a,A,' _ZdlPv(l);' if d else ''),'Destructor of the counted list: takes every item out%s.'%(' and frees it' if d else ''))
N2='Destructor of the counted list: takes every item out%s.'
for a,A,M,d in (('00bcfa14','0137bc08','0137bbe8',0),('00bcf4b4','0137bc18','0137bbc8',0),('00bcf220','0137bc28','0137bbe0',0),('00bcf8b8','0137bc08','0137bbe8',1),('00bcf75c','0137bc28','0137bbe0',1),('00bcf358','0137bc18','0137bbc8',1)):
    w(a,'extern void* g_%s[];\nextern void* g_%s[];\n'%tuple(sorted((A,M)))+(D if d else '')+'extern "C" void fn_%s(L* l) { *(void***)l = g_%s; *(void***)l = g_%s; l->clear();%s }\n'%(a,M,A,' _ZdlPv(l);' if d else ''),N2%(' and frees it' if d else ''))
a='00bcf5ec'; A,B,M='0137bc18','0137bce8','0137bbd8'
G=''.join('extern void* g_%s[];\n'%x for x in sorted({A,B,M}))+D
V=['struct A : L { ~A() { *(void***)this = g_A; clear(); } };\nextern "C" void fn_00bcf5ec(A* b) { *(void***)b = g_B; *(void***)b = g_M; b->A::~A(); _ZdlPv(b); }\n',
'struct A : L { ~A() { *(void***)this = g_A; clear(); } };\nstruct M : A { ~M() { *(void***)this = g_M; } };\nextern "C" void fn_00bcf5ec(M* b) { *(void***)b = g_B; b->M::~M(); _ZdlPv(b); }\n',
'struct M : L { ~M() { *(void***)this = g_M; *(void***)this = g_A; clear(); } };\nstruct B : M { ~B() { *(void***)this = g_B; } };\nextern "C" void fn_00bcf5ec(B* b) { b->B::~B(); _ZdlPv(b); }\n',
'struct A : L { ~A() { *(void***)this = g_A; clear(); } };\nstruct M : A { ~M() { *(void***)this = g_B; *(void***)this = g_M; } };\nextern "C" void fn_00bcf5ec(M* b) { b->M::~M(); _ZdlPv(b); }\n',
'extern "C" void fn_00bcf5ec(L* l) { *(void***)l = g_B; *(void***)l = g_M; *(void***)l = g_A; l->clear(); _ZdlPv(l); }\n']
for v in V: w(a,G+v.replace('g_A','g_'+A).replace('g_B','g_'+B).replace('g_M','g_'+M),N2%' and frees it')
