from tr import *
import itertools,os,re
S=os.environ['S']; W='#include "wkc2.h"\n'
fs=[];gs=[];lab=[]
O=['n = 0; p = 0; a = 0; b = 0;','n = 0; a = 0; b = 0; p = 0;','p = 0; n = 0; a = 0; b = 0;']
T_=lambda o:re.sub(r'(\w) =',r't->\1 =',o)
AD=[lambda o:'~VB() { u32 q = (u32)this; VB* t = (VB*)q; %s }'%T_(o),lambda o:'~VB() { union { u32 u; VB* v; } x; x.v = this; VB* t = (VB*)x.u; %s }'%T_(o),lambda o:'~VB() { union { u32 u; VB* v; } x; x.u = (u32)this; VB* t = x.v; %s }'%T_(o),lambda o:'void z() { %s } ~VB() { ((VB*)(u32)this)->z(); }'%o,lambda o:'static void z(u32 q) { VB* t = (VB*)q; %s } ~VB() { z((u32)this); }'%T_(o), lambda o:'static void z(VB* t) { %s } ~VB() { z(this); }'%T_(o)]
ST=['struct V : VB { void clear() { @L @1 } ~V() { clear(); } };','struct V { VB i; void clear() { E* p = i.p; u32 n = i.n; @L @2 } ~V() { clear(); } };','struct VM : VB { void clear() { @L @1 } };\nstruct V : VM { ~V() { clear(); } };']
BB=['struct Obj : Bs { V v; virtual ~Obj() { } };\n','struct Obj : Bs { V v; virtual ~Obj() { v.clear(); } };\n']
for o1,o2,ad,st,lp,bb in itertools.product(O,O,AD,ST,('if (p && n) { E* e = p; for (u32 i = n; i != 0; i--, e++) e->~E(); }','if (p) { E* e = p; for (u32 i = n; i != 0; --i) { e->~E(); ++e; } }'),(0,1)):
    s=W+'void operator delete(void* p) throw() __asm__("fn_01056574");\nextern "C" void fn_00085244(void*);\nstruct E { char p[160]; ~E() __asm__("fn_0018af00"); };\nstruct VB { E* p; u32 n; u32 a, b; %s };\n%s\n'%(ad(o2),(st if not bb else st.replace('~V() { clear(); }','')).replace('@L',lp).replace('@1',o1).replace('@2',re.sub(r'(\w) =',r'i.\1 =',o1)))
    s+='struct Bs { virtual void k(); virtual ~Bs() { fn_00085244(this); } char q[36]; };\n'+BB[bb]
    gs.append(s+'extern "C" void @(Obj* o) { o->Obj::~Obj(); }\n'); fs.append(s+'extern "C" void @(Obj* o) { o->Obj::~Obj(); operator delete(o); }\n')
if __name__=='__main__':
    r=go('00beb4f0',gs,D=40,out=S+'/g_00beb4f0.cpp'); print(r[3][-900:]); go('00beb3e4',fs,D=0,out=S+'/g_00beb3e4.cpp')
