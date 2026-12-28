import os; S=os.environ['S']; from kp import *
s=open(S+'/t86.cpp').read()
X=['for (int i = 0; i < 2; ++i) ;','if (this == 0) return;','if ((u32)this == (u32)-1) return;','int e = 0; for (int i = 0; i < 1; ++i) e += i; if (e) return;','if (__builtin_constant_p(*(int*)this)) return;','do { } while (0);','if (this == (void*)4) return;']
J=[(s,('-',))]
import re
m=re.search(r'explicit re_00bb8614\(const Ss& m\)[^{]*\{\}',s).group(0)
for n,x in enumerate(X):
  y=x.replace('return','goto z')
  J.append(('#define GS_DB %s\n'%x+s,(n,'DB'))); J.append(('#define GS_DE %s\n'%x+s,(n,'DE'))); J.append((s.replace(m,m[:-1]+' '+x+' }'),(n,'RE'))); 
R=run('00bb8614','_ZN11Lc_00bb8614C1EPKci',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R]); open(S+'/t96.cpp','w').write(J[R[0][2]][0])
