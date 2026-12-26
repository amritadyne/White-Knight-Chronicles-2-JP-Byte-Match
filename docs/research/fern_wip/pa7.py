from fx import *
from pa4 import M,TT,LK
F.clear()
a='00ac8b04'
L=V('#include "wkc2.h"\n'+M+TT.replace('void* d','T* d')+X(a,'bool fn_00c5eb48(T*)',*LK)+'@1\nvoid* f(T* t) { fn_00c5eb48(t); fn_00adfe40(&t->m); @0 }\n// as ._Z1fP1T 00ac8b04\n',['void* r = t->p; if (r) { fn_00adfd88(&t->m); return r; } T* d = t->d; if (d == 0) { fn_00adfd88(&t->m); return 0; } fn_00adfd88(&t->m); return g(d);','void* r = t->p; if (r == 0) { T* d = t->d; if (d) { fn_00adfd88(&t->m); return g(d); } } fn_00adfd88(&t->m); return r;'],['static void* g(T*) __attribute__((alias("_Z1fP1T")));','void* f(T*); static void* g(T*) __attribute__((alias("_Z1fP1T")));'])
import subprocess
for i,x in enumerate(L):
    open('build/try/z8b.cpp','w').write('extern "C" void stub_any();\n'+x); r=subprocess.run(['python3','tools/try.py','build/try/z8b.cpp','-d','-O2'],capture_output=True,text=True).stdout
    print(i,[l for l in r.split('\n') if 'error' in l or '%' in l][:3]); print('\n'.join([l for l in r.split('\n') if ' b ' in l or l[:1] in '!~'][-12:]) if i==0 else '')
