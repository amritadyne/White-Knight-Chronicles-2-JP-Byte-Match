from k3 import *
import os
S=os.environ['S']
print('-----')
CM='// Destructor of a counted object that owns three buffers of different types.\n'
H='template <class K> struct H { K* p; ~H() { %s } };\n'
BD='struct B0 { virtual void k(); virtual ~B0() { } };\nstruct B : B0 { virtual ~B() { } };\n'
fs=[];g=[]
OD=['void operator delete(void* p) { fn_00bc3c50(tls, p, ((Hd*)p)->sz, 22); }','void operator delete(void* p) { fn_00bc3c50(tls, p, ((@*)p)->sz, 22); }']
TL='extern "C" void fn_00bc3c50(void*, void*, int, int);\nextern __thread void* tls;\nstruct Hd { void* v; u16 sz; };\n'
for f in ('if (p) fn_00bc3a10(p); p = 0;','if (p) { fn_00bc3a10(p); p = 0; }'):
    b=W+'extern "C" void fn_00bc3a10(void*);\n'+H%f+BD
    t='struct @ : B { u16 sz; u16 q; char c[80]; H<char> a; H<int> b; char d[12]; H<short> e; OD virtual ~@(); };\n@::~@() { }\n'
    fs.append(b+t.replace('OD ',''))
    for o in OD: g.append(b.replace('struct B0',TL+'struct B0')+t.replace('OD',o))
for a,fs,sy in (('00bdb3ac',fs,'_ZN%d@D1Ev'),('00bdb4d0',g,'_ZN%d@D0Ev')):
    n='obj_'+a
    r=go(a,[x.replace('@',n) for x in fs],D=40,sym=(sy%len(n)).replace('@',n),out=S+'/h_%s.cpp'%a)
    if r[0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(CM+r[3])
