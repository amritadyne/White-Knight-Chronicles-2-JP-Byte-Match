import oe9; from oe9 import *
import od9
F.clear()
for i in (26,29,50): print(od9.R[i][:230])
RL=[]
for i in range(len(od9.R)):
  r=od9.R[i]
  for y in ('X* const y = x; ','X* y = x; '):
    a,b=r.split('{ ',1)
    for sub in ((r'c (==|!=) x',r'c \1 y'),(r'\*p (==|!=) x',r'*p \1 y'),(r'(c = \*p\)) != x',r'\1 != y'),(r'c (==|!=) x',r'y \1 c'),(r'\*p (==|!=) x',r'y \1 *p'),(r'\(c = \*p\) != x',r'y != (c = *p)')):
      b2=re.sub(sub[0],sub[1],b)
      if b2!=b: RL.append(a+'{ '+y+b2); RL.append(a+'{ '+b2.replace('X** p =',y+'X** p =',1).replace('X** p;',y+'X** p;',1))
RL=sorted(set(RL)); print(len(RL))
import random; random.seed(1); RL=random.sample(RL,min(len(RL),500))
for r in RL:
  C('00ad7ef0','P1TP1Xyc',z+XT.replace('bool','char')+FE+S21+M_+'struct T { u64 z[7]; M m; u32 z2[108]; X* l; };\n'+r+'void f(T* t, X* x, u64 v, char b) { if (unlikely(!fn_00c5f334(t)) || unlikely(!fn_00c5eb70(x))) return; fn_00adfe40(&t->m); if (rm(&t->l, x)) { x->v = v; x->b = b; fn_00ad2178(t, x); } fn_00adfd88(&t->m); }')
if __name__=='__main__':
  for a in sys.argv[1:] or F:
    r=par(a,F[a],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:10])
