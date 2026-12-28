from k3 import *
import os
S=os.environ['S']
print('-----')
fs=[]
AR=['template <class E> struct hkArray { E* d; int n; int cap; ~hkArray() { if (cap >= 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } };','template <class E> struct hkArray { E* d; int n; int cap; bool own() const { return cap >= 0; } int c() const { return cap & 0x3fffffff; } ~hkArray() { if (own()) fn_00bc3c50(tls_r.f_0, d, c() * sizeof(E), 24); } };','template <class E> struct hkArray { E* d; int n; int cap; void rel() { if ((cap & 0x80000000) == 0) fn_00bc3c50(tls_r.f_0, d, (cap & 0x3fffffff) * sizeof(E), 24); } ~hkArray() { rel(); } };']
TT=['struct @ { u32 v; hkArray<E48> a, b; hkArray<u32> c; u32 q; hkArray<u32> e; ~@(); };\n@::~@() { }\n','struct M { u32 v; hkArray<E48> a, b; ~M() { } };\nstruct @ { M m; hkArray<u32> c; u32 q; hkArray<u32> e; ~@(); };\n@::~@() { }\n','struct L { hkArray<u32> c; u32 q; };\nstruct @ { u32 v; hkArray<E48> a, b; L l; L m; ~@(); };\n@::~@() { }\n']
for a,t,tl in itertools.product(AR,TT,('struct tlsr { void* f_0; }; extern __thread tlsr tls_r;','struct tlsr { char* f_0; }; extern __thread tlsr tls_r;')):
    fs.append(W+tl+'\nextern "C" void fn_00bc3c50(void*, const void*, int, int);\n'+a+'\nstruct E48 { char p[48]; };\n'+t.replace('@','arr_00bdd2c4'))
for fl in (['-O2'],['-O2','-fno-strict-aliasing']):
    r=go('00bdd2c4',fs,fl=fl,D=30,th=2,sym='_ZN12arr_00bdd2c4D1Ev',out=S+'/h_00bdd2c4.cpp')
    if r[0]==0: open(S+'/q3/%s_00bdd2c4.cpp'%('sg' if len(fl)==1 else 'sn'),'w').write('// Destructor of an object with four Havok arrays.\n'+r[3]); break
