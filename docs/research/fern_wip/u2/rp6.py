from rp1 import *
import re
s=open(S+'/u2/last_00b69908.cpp').read(); V=[]
for a in (0,1):
 for b in (0,1):
  for c in (0,1):
   v=s
   if a: v=v.replace('return eq(&k, q) ? this : 0; } }; inline','return eq(q, &k) ? this : 0; } }; inline')
   if b: v=v.replace('if (*x != *y)','if (*y != *x)',1)
   if c: v=v.replace('return e8(x, y, r)','return e8(y, x, r)')
   V.append(v)
go('00b69908',V)
s=open(S+'/u2/last_00b10204.cpp').read(); V=[s]
V.append(s.replace('P(stub_b)','P("ColMesh ")').replace('P(stub_e)','P("FrameIndex = ")').replace('P(stub_f)','P("VertexNum   = ")'))
I='static inline void ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) P(stub_a); }'; assert I in s
for n in ('static inline void ind(int n) { if (n > 64) return; for (int i = 0; i < n; i++) P(stub_a); }','static inline void ind(const int& n) { if (n <= 64) for (int i = 0; i < n; i++) P(stub_a); }','static inline void ind(int n) { if (n <= 64) { int i = 0; while (i < n) { P(stub_a); i++; } } }','static inline void* ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) P(stub_a); return stub_o; }','static inline void ind(int n) { if (n > 0 && n <= 64) for (int i = 0; i < n; i++) P(stub_a); }'):
  V+= [v.replace(I,n) for v in V[:2]]
V+=[v.replace('P(x) fn_00c61740(stub_o, x)','P(x) fn_00c61740(o_, x)').replace('static inline void ind(int n) {','static inline void ind(void* o_, int n) {').replace('ind(n);','ind(o_, n);').replace('T* t, int n) {','T* t, int n) { void* o_ = stub_o;') for v in V[:2]]
go('00b10204',V)
