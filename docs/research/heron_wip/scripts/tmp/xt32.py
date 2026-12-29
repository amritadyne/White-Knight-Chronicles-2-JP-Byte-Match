import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
from multiprocessing import Pool
f='build/heron/uk/006784e0.cpp'; t=open(f).read()
m=re.search(r'if \(s->g\(\) != 1\) \{ char\* p',t)
print(m and m[0])
C=['s->g() != 1','s->g() < 1','s->g() <= 0','1 - s->g()','!(s->g() & 1)','(s->g() ^ 1)','s->g() + 0 == 0','(u8)s->g() == 0','(s16)s->g() == 0','(u32)s->g() == 0','s->g() == 0 ? true : false','!(s->g() ? 1 : 0)','bw(s->g()) == 0','bw(!s->g())','s->g() == false','(bool)s->g() == false','!((bool)s->b30)','s->b30 == 0','s->b30 != 1','!iv(s->b30)','!uv(s->b30)','!bv(s->b30)','iv(s->g()) == 0','!nz(s->g())','iq(s->g())','!iv8(s->b30)']
H='static inline int iv(int x) { return x; } static inline u32 uv(u32 x) { return x; } static inline bool bv(int x) { return x != 0; } static inline int nz(int x) { return x != 0; } static inline bool iq(int x) { switch (x) { case 0: return true; } return false; } static inline u8 iv8(u8 x) { return x; }\n'
g='extern "C" int fn_006784e0('
S=[]
for c in C:
  S.append((t[:m.start()]+'if ('+c+') { char* p'+t[m.end():]).replace('struct M4 {',H+'struct M4 {',1))
S.append((t[:m.start()]+'int gg = s->g(); if (!gg) { char* p'+t[m.end():]))
for ty in ('int','u8','bool','u32'):
  S.append((t[:m.start()]+'if (!s->g()) { char* p'+t[m.end():]).replace('b30:1,','b30:1,').replace('int g() const { return b30; }','%s g() const { %s r = b30; return r; }'%(ty,ty)))
R=Pool(4).map(ns,S)
o=sorted(range(len(S)),key=lambda q:R[q]); print([(R[q],C[q] if q<len(C) else q) for q in o[:8]]); print(R[-5:])
open(f,'w').write(S[o[0]])
