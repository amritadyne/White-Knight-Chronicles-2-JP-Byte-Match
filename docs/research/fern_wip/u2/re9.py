from rf1 import *
import tryd,re,itertools
s=open(S+'/u2/efd8d.cpp').read(); V=[];N=[]
a=s.index('struct Bs {'); b=s.index('Zr* u1()'); pre=s[:a]; post=s[b:]
MID=['extern u32 g_rw; extern Sb g_b[31]; extern u64 g_m[3];\nSb* f0(u32 i) { g_rw = 0; return g_b + i; }\nu64* f1() { return g_m; }\nAl ga; Al2 gb;\nSb g_b[31];\nu32 g_rw; u64 g_m[3];\n',
'struct Bs { Sb b[31]; };\nextern u32 g_rw; extern Bs g_b; extern u64 g_m[3];\nSb* f0(u32 i) { g_rw = 0; return g_b.b + i; }\nu64* f1() { return g_m; }\nAl ga; Al2 gb;\nBs g_b;\nu32 g_rw; u64 g_m[3];\n',
'struct Bs { Sb b[31]; Bs() {} ~Bs() {} };\nextern u32 g_rw; extern Bs g_b; extern u64 g_m[3];\nSb* f0(u32 i) { g_rw = 0; return g_b.b + i; }\nu64* f1() { return g_m; }\nAl ga; Al2 gb;\nBs g_b;\nu32 g_rw; u64 g_m[3];\n',
'struct Bs { Sb b[31]; Bs() {} ~Bs() {} };\nstruct Gm { u32 rw; Bs a; u64 m[3]; Al x; Al2 y; };\nextern Gm g_01550498_;\nSb* f0(u32 i) { return g_01550498_.a.b + i; }\nGm g_01550498_;\n',
'struct Bs { Sb b[31]; Bs() {} ~Bs() {} };\nstruct Gm { u32 rw; Bs a; u64 m[3]; };\nextern Gm g_01550498_; extern Al ga; extern Al2 gb;\nvoid* f0(u32 i) { return g_01550498_.a.b + i; }\nvoid* f2() { return &ga; } void* f3() { return &gb; }\nAl ga; Al2 gb;\nGm g_01550498_;\n',
'template <class T, int N> struct Sg { static T v; }; template <class T, int N> T Sg<T, N>::v;\nstruct Gm { u32 rw; Sb b[31]; u64 m[3]; };\nextern Gm g_01550498_;\nvoid* f0(u32 i) { return g_01550498_.b + i; }\nAl ga; Al2 gb;\nGm g_01550498_ __attribute__((aligned(16)));\n']
for m in MID:
  V.append(pre+m+post)
r=tryd.score('00b2efd8',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print('; '.join(r[i][1])[:500]); print('; '.join(r[0][1])[:900])
