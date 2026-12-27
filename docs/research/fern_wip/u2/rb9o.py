from rf1 import *
import tryd,re,itertools
s=open('build/try/qx_w3.cpp').read(); V=[];N=[]
B='struct Bs { Sb b[31]; Bs() {} ~Bs() {} };'; assert B in s
for bs in (B,'struct Bs { Sb b[31]; Bs() : b() {} ~Bs() {} };','struct Bs { Sb b[31]; ~Bs() {} };','struct Bs { Sb b[31]; Bs() {} };','struct Bs { Sb b[31]; };','template <class T, int N> struct Ar { T b[N]; Ar() {} ~Ar() {} }; typedef Ar<Sb, 31> Bs;'):
 for g in ('struct Gm { u32 rw; Bs a; u64 m[3]; };','struct Gm { u32 rw; Bs a; u64 m[3]; Gm() {} ~Gm() {} };','struct Gm { u32 rw; Bs a; u64 m[3]; Gm() {} };','struct Gm { u32 rw; Bs a; u64 m[3]; ~Gm() {} };','struct Gw { u32 rw; Gw() {} ~Gw() {} }; struct Gm { Gw rw; Bs a; u64 m[3]; };'):
  for sd in ('','~Sb() {} '):
   V.append(s.replace(B,bs).replace('struct Gm { u32 rw; Bs a; u64 m[3]; };',g).replace('Sb() {',sd+'Sb() {',1)); N.append((bs[:60],g[:70],sd))
r=tryd.score('00b2efd8',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])); open(S+'/u2/efd8c.cpp','w').write(V[i])
