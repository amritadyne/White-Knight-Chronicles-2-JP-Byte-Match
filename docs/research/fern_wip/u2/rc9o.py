from rf1 import *
import tryd,re,itertools
s=open('build/try/qx_w3.cpp').read() if 0 else open(S+'/u2/efd8c.cpp').read(); V=[];N=[]
B='struct Bs { Sb b[31]; Bs() {} ~Bs() {} };'; G='struct Gm { u32 rw; Bs a; u64 m[3]; };'; F='g_01550498_.a.b + i'
for b,g,f in [('struct Bs { u32 rw; Sb b[31]; };','struct Gm { Bs a; u64 m[3]; };',F),('struct Bs { u32 rw; Sb b[31]; };','struct Gm : Bs { u64 m[3]; };','g_01550498_.b + i'),
 ('struct Rw { u32 rw; };','struct Gm : Rw { Sb b[31]; u64 m[3]; };','g_01550498_.b + i'),('struct Rw { u32 rw; Rw() {} };','struct Gm { Rw rw; Sb b[31]; u64 m[3]; };','g_01550498_.b + i'),
 ('struct Rw { u32 rw; ~Rw() {} };','struct Gm { Rw rw; Sb b[31]; u64 m[3]; };','g_01550498_.b + i'),
 ('struct Rw { u32 rw; Rw() {} ~Rw() {} }; struct Mt { u64 m[3]; Mt() {} ~Mt() {} };','struct Gm { Rw rw; Sb b[31]; Mt m; };','g_01550498_.b + i'),
 ('struct Rw { u32 rw; Rw() {} ~Rw() {} }; struct Mt { u64 m[3]; Mt() {} ~Mt() {} };','struct Gm { Rw rw; Sb b[31]; Mt m; Gm() {} ~Gm() {} };','g_01550498_.b + i'),
 ('struct Bs { Sb b[31]; };','struct Gm { u32 rw; Bs a; u64 m[3]; };',F)]:
 for z in ('Sb* f0(u32 i) { return FF; }\n','void f0() { g_01550498_.RW = 0; }\n','Gm* f0() { return &g_01550498_; }\n','static inline Gm* f0() { return &g_01550498_; }\nu32 f1() { return *(u32*)f0(); }\n'):
  for p in ('','void pd1(u32* a) { *a = 1; }\n'):
   x=s.replace(B,b).replace(G,g).replace('Sb* f0(u32 i) { return %s; }\n'%F,p+z.replace('FF',f)).replace('RW','a.rw' if 'Bs a' in g and 'rw' in b else 'rw.rw' if 'Rw rw' in g else 'rw')
   V.append(x); N.append((b[:40],z[:20],p[:4]))
r=tryd.score('00b2efd8',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])); open(S+'/u2/efd8e.cpp','w').write(V[i])
