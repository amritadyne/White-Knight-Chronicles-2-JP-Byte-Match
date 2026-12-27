import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/best/00b5ac68.cpp').read()
A0='u32 v = 43748; if (25 == k) { v = 43667; fn_00b84d78(t->a, 43767 & v); } else fn_00b84d78(t->a, 43767 & v);'; assert A0 in s
V=[]
IN='static inline u32 rm(int k) { if (k == 25) return 43667; return 43748; }\nstatic inline u32 rn(int k) { return k == 25 ? 43667 : 43748; }\nstatic inline u32 an(u32 a, u32 b) { return a & b; }\nstruct Fl { u32 v; Fl(u32 x) : v(x) {} Fl operator&(const Fl& o) const { return Fl(v & o.v); } };\nstatic inline void sr(void* a, u32 r, u32 m) { fn_00b84d78(a, r & m); }\nstatic inline void sq(void* a, u32 r) { u32 m = 43767; fn_00b84d78(a, r & m); }\nstatic const u32 gm = 43767;\n'
B=['u32 m = 43767; u32 v; if (k == 25) v = 43667; else v = 43748; fn_00b84d78(t->a, v & m);','fn_00b84d78(t->a, rm(k) & 43767);','fn_00b84d78(t->a, rn(k) & 43767);','sr(t->a, rm(k), 43767);','sr(t->a, rn(k), 43767);','sq(t->a, rm(k));','fn_00b84d78(t->a, (Fl(rn(k)) & Fl(43767)).v);','fn_00b84d78(t->a, (Fl(rm(k)) & Fl(43767)).v);','if (k == 25) sr(t->a, 43667, 43767); else sr(t->a, 43748, 43767);','if (k != 25) sr(t->a, 43748, 43767); else sr(t->a, 43667, 43767);','u32 v = 43748; if (k == 25) v = 43667; v &= 43767; fn_00b84d78(t->a, v);','u32 v = 43748; if (k == 25) v = 43667; u32 m = 43767; m &= v; fn_00b84d78(t->a, m);','u64 v = 43748; if (k == 25) v = 43667; v &= 43767; fn_00b84d78(t->a, v);','u64 v = k == 25 ? 43667ull : 43748ull; fn_00b84d78(t->a, v & 43767ull);','if (k == 25) { u32 v = 43667; v &= 43767; fn_00b84d78(t->a, v); } else { u32 v = 43748; v &= 43767; fn_00b84d78(t->a, v); }','u16 v = k == 25 ? 43667 : 43748; u16 m = 43767; fn_00b84d78(t->a, v & m);','fn_00b84d78(t->a, (u16)rn(k) & (u16)43767);']
B+=['volatile u32 m = 43767; '+B[0][15:]]
for b in B:
 for u in ('unsigned','signed'):
  x=s.replace('T* f(',IN+'T* f(').replace(A0,b)
  if u=='signed': x=x.replace('void fn_00b84d78(void*, u32)','void fn_00b84d78(void*, int)').replace('static inline u32 r','static inline int r')
  V.append(x)
r,D=bat.score('00b5ac68',V,fl=['-O2']); print(r); go('00b5ac68',V)
