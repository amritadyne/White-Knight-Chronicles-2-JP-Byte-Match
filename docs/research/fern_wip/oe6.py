import od9; from od9 import *
F.clear()
seen=set()
for r in R:
 for w in range(4):
  r2=r
  if w==1: r2=re.sub(r'\) \{ ',') { X* const y = x; ',r,1).replace('== x)','== y)').replace('!= x)','!= y)').replace('!= x)','!= y)')
  sig=['X* x','X* x','X* const x','X* a'][w]; pre='X* x = a; ' if w==3 else ''
  C('00ad7ef0','P1TP1Xyc',z+XT.replace('bool','char')+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+(r2 if w!=2 else r2.replace('X*& x','X* const& x'))+'void f(T* t, %s, u64 v, char b) { %sif (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { fn_00adfe40(&t->m); if (rm(&t->l, x)) { x->v = v; x->b = b; fn_00ad2178(t, x); } fn_00adfd88(&t->m); } }'%(sig,pre))
if __name__=='__main__':
    r=par('00ad7ef0',F['00ad7ef0'],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:16])
