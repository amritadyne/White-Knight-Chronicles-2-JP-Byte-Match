import od7; from od7 import *
F.clear()
R=[]
A_='X* n = x->nx; *p = n; x->nx = 0; '
B_='*p = x->nx; x->nx = 0; '
for cmp_ in ('(u32)*p == (u32)x','c == x','x == c','(int)c - (int)x == 0','!(c != x)'):
 for asg in (A_,B_,'x->nx = 0; '):
  pr='X* n = x->nx; *p = n; ' if asg=='x->nx = 0; ' else ''
  for y in ('','X* const y = x; '):
   cm=cmp_.replace('x','y') if y else cmp_
   R.append('static inline bool rm(X** h, X* x) { %sif (unlikely(x == 0)) return false; X** p = h; X* c = *p; while (!(%s)) { if (c == 0) return false; p = &c->nx; c = *p; } if (x == 0) return false; %s%sreturn true; }\n'%(y,cm,pr,asg))
   R.append('static inline X** fd(X** h, X* x) { X** p = h; X* c = *p; while (!(%s) && c != 0) { p = &c->nx; c = *p; } return p; }\nstatic inline bool rm(X** h, X* x) { %sif (unlikely(x == 0)) return false; X** p = fd(h, x); if (x == 0) return false; %s%sreturn true; }\n'%(cmp_,y,pr,asg))
ST=['x->v = v; x->b = b; ','x->b = b; x->v = v; ','x->set(v, b); ','x->w = W(v, b); ','W w(v, b); x->w = w; ']
XT2='struct W { u64 v; bool b; W() {} W(u64 a, bool c) : v(a), b(c) {} };\nstruct X { X* nx; u32 z4; union { struct { u64 v; bool b; }; }; void set(u64 a, bool c) { v = a; b = c; } };\n'
XT3='struct W { u64 v; bool b; W() {} W(u64 a, bool c) : v(a), b(c) {} };\nstruct X { X* nx; u32 z4; W w; };\n'
for r in R:
  for i,s in enumerate(ST):
    C('00ad7ef0','P1TP1Xyb',z+(XT3 if i>2 else XT2)+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* x, u64 v, bool b) { if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { fn_00adfe40(&t->m); if (rm(&t->l, x)) { %sfn_00ad2178(t, x); } fn_00adfd88(&t->m); } }'%s)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],240); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
