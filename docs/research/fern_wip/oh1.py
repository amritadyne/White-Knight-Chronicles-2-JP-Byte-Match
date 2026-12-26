import bat,re,os,itertools
S=os.environ['S']
import of1,od9
# 7ef0 : every rm form x user forms, batch
base=[x[1] for x in of1.F['00ad7ef0']]
r,D=bat.score('00ad7ef0',base); o=sorted(range(len(r)),key=lambda i:r[i]); print([r[i] for i in o[:10]],len(r))
L=[base[i] for i in o[:40]]; L2=[]
for s in L:
  for a,b in (('X* x, u64 v','X* const x, u64 v'),('void f(T* t, X* x, u64 v, char b) { ','void f(T* t, X* a, u64 v, char b) { X* x = a; '),('void f(T* t, X* x, u64 v, char b) { ','void f(T* t, X* x, u64 v, char b) { X* y = x; '),('if (unlikely(!fn_00c5f334(t)) || unlikely(!fn_00c5eb70(x))) return; ','if (unlikely(!fn_00c5f334(t))) return; X* y = x; if (unlikely(!fn_00c5eb70(x))) return; ')):
    s2=s.replace(a,b)
    if 'X* y = x' in b:
      for sub in (('rm(&t->l, x)','rm(&t->l, y)'),('fn_00ad2178(t, x)','fn_00ad2178(t, y)'),('x->v = v; x->b = b','y->v = v; y->b = b'),('fn_00c5eb70(x)','fn_00c5eb70(y)')): L2.append(s2.replace(*sub)); L2.append(s2.replace(*sub).replace('X* y = x','X* const y = x'))
    else: L2.append(s2)
r,o=bat.sweep_('00ad7ef0',L2,500)
for i in o[:2]: print(re.search(r'static inline bool rm.*\n',L2[i])[0],re.search(r'\nvoid f.*',L2[i])[0])
