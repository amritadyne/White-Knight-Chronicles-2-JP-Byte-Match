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
import sys
def tryall(a,V,A,M,B=None):
    global n; R=[]
    for i,v in enumerate(V):
        n+=1; g=''.join('extern void* g_%s[];\n'%x for x in sorted({A,M}|({B} if B else set()))); d=D if '_ZdlPv' in v else ''
        s='// Destructor of the counted list: takes every item out%s.\n'%(' and frees it' if d else '')+H+g+d+v.replace('g_A','g_'+A).replace('g_M','g_'+M).replace('g_B','g_'+(B or '')).replace('FN','fn_'+a)
        q=swd.compf('fn_'+a,n,s,['-O2']); R.append((bat.sc(bat.target(a),q[1]) if q!='x' else 9999,i,s))
    R.sort(); print(a,[r[:2] for r in R[:6]],swd.ERR[-1:] if R[0][0]==9999 else ''); s=R[0][2]
    if R[0][0]==0: open(S+'/gm/u2_%s.cpp'%a,'w').write(s+'// as .fn_%s %s\n'%(a,a))
    else: open(S+'/x5_%s.cpp'%a,'w').write(s)
A1='struct A : L { ~A() { *(void***)this = g_A; clear(); } };\n'; A2='struct A : L { void d() { *(void***)this = g_A; clear(); } };\n'; A3='static inline void da(L* l) { *(void***)l = g_A; l->clear(); }\n'
A4='static inline void sv(void* p, void** v) { *(void***)p = v; }\n'
V=[A1+'extern "C" void FN(A* b) { *(void***)b = g_M; b->A::~A(); }\n',A2+'extern "C" void FN(A* b) { *(void***)b = g_M; b->d(); }\n',A3+'extern "C" void FN(L* b) { *(void***)b = g_M; da(b); }\n',
A4+'extern "C" void FN(L* b) { sv(b, g_M); sv(b, g_A); b->clear(); }\n',
'extern "C" void FN(L* b) { *(void***)b = g_M; *(void**)b = (void*)g_A; b->clear(); }\n','extern "C" void FN(L* b) { *(void**)b = (void*)g_M; *(void***)b = g_A; b->clear(); }\n',
A1+'extern "C" void FN(L* b) { *(void***)b = g_M; ((A*)b)->A::~A(); }\n',
'extern "C" void FN(L* b) { *(volatile u32*)b = (u32)g_M; *(void***)b = g_A; b->clear(); }\n',
'extern "C" void FN(L* b) { *(void***)b = g_M; *(u32*)b = (u32)g_A; b->clear(); }\n',
'extern "C" void FN(L* b) { *(u32*)b = (u32)g_M; *(void***)b = g_A; b->clear(); }\n',
'struct M : L { ~M() { *(void***)this = g_M; { *(void**)this = g_A; clear(); } } };\nextern "C" void FN(M* b) { b->M::~M(); }\n',
'struct M : L { void d() { *(void***)this = g_M; { *(void**)this = g_A; clear(); } } };\nextern "C" void FN(M* b) { b->d(); }\n',
A1+'struct M : A { ~M() { *(void***)this = g_M; } };\nextern "C" void FN(L* b) { ((M*)b)->M::~M(); }\n',
A2+'struct M : A { void e() { *(void***)this = g_M; d(); } };\nextern "C" void FN(M* b) { b->e(); }\n',
A2+'struct M : A { void e() { *(void***)this = g_M; d(); } };\nextern "C" void FN(L* b) { ((M*)b)->e(); }\n',
'struct A : L { void d(); };\ninline void A::d() { *(void***)this = g_A; clear(); }\nstruct M { A a; void e() { *(void***)this = g_M; a.d(); } };\nextern "C" void FN(M* b) { b->e(); }\n',
'extern "C" void FN(L* b) { *(void***)b = g_M; L* c = b; *(void***)c = g_A; c->clear(); }\n']
DD=[v.rstrip()[:-1]+' _ZdlPv(b); }\n' for v in V]
if __name__=='__main__':
    for a,A,M in (('00bcfa14','0137bc08','0137bbe8'),('00bcf4b4','0137bc18','0137bbc8'),('00bcf220','0137bc28','0137bbe0')): tryall(a,V,A,M)
    for a,A,M in (('00bcf8b8','0137bc08','0137bbe8'),('00bcf75c','0137bc28','0137bbe0'),('00bcf358','0137bc18','0137bbc8')): tryall(a,DD,A,M)
