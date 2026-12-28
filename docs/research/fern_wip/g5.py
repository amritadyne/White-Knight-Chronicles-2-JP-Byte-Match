from tr import *
import itertools,os
S=os.environ['S']; W='#include "wkc2.h"\n'
fs=[]
for p,q,ini in itertools.product(itertools.permutations('abc'),itertools.permutations('abc'),range(5)):
    c=' '.join('u32 %s_ = v.%s;'%(x,x) for x in p); d=' '.join('w.%s = %s_;'%(x,x) for x in q); e=' '.join('w.%s = u.%s;'%(x,x) for x in q); g=' '.join('u.%s = v.%s;'%(x,x) for x in p)
    cl=['%s V w; %s fn_0002b8ec(w, p, 0);'%(c,d),'V u; %s V w; %s fn_0002b8ec(w, p, 0);'%(g,e),'V u; %s fn_0002b8ec(cp(u), p, 0);'%g,'','V u = { v.a, v.b, v.c }; V w; %s fn_0002b8ec(w, p, 0);'%e][ini]
    if ini==3: continue
    fs.append(W+'extern "C" long fn_01057b68(long);\nstruct V { u32 a, b, c; };\nextern "C" void fn_0002b8ec(V v, void* p, int z);\nstatic inline V cp(const V& u) { V w; %s return w; }\nextern "C" void @(void* p, V v, int* fd) throw()\n{\n    if (*fd > 0) { fn_01057b68(*fd); *fd = 0; }\n    %s\n}\n'%(e,cl))
go('00be792c',fs,D=20,out=S+'/g_00be792c.cpp')

