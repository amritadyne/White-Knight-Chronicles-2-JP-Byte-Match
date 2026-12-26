import od3; from od3 import *
F.clear()
XT='struct X { X* nx; u32 z4; u64 v; bool b; };\n'
S21=stf('X*','fn_00ad2178',['void*','X*'])
R=[]
for y in ('X* y = x; ',''):
 Y='y' if y else 'x'
 for tst in ('*p != Y && *p != 0','*p && *p != Y'):
  for lp in ('X** p = h; X* c = *p; while (CT) { p = &c->nx; c = *p; } ','X** p = h; while (T) p = &(*p)->nx; ','X** p; for (p = h; T; p = &(*p)->nx) ; '):
   for ck in ('x == 0','y == 0','*p == 0'):
    if 'y' in ck and not y: continue
    for asg in ('*p = x->nx; x->nx = 0; ','X* n = x->nx; *p = n; x->nx = 0; '):
     t=tst.replace('Y',Y)
     R.append('static inline bool rm(X** h, X* x) { %sif (unlikely(x == 0)) return false; %sif (%s) return false; %sreturn true; }\n'%(y,lp.replace('CT',t.replace('*p','c')).replace('T',t),ck,asg))
for r in R:
   for o in ('x->v = v; x->b = b; ',):
    for w in (0,1):
     C('00ad7ef0','P1TP1Xyb',z+XT+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* %s, u64 v, bool b) { %sif (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { fn_00adfe40(&t->m); if (rm(&t->l, x)) { %sfn_00ad2178(t, x); } fn_00adfd88(&t->m); } }'%(['x','a'][w],['','X* x = a; '][w],o))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],180); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
