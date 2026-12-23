import l3; from l3 import *
from pure import pure
F.clear()
for x in ('00b0c244','00b0ca50','00b217a4'):
 for li in (0,1,2):
  for fi in 'abcde':
   for g in 'CF':
    for bi in ('0','1') if x=='00b0c244' else '0':
     F.setdefault(x,[]).append(('%d%s%s%s'%(li,fi,g,bi),pure(mk(x,li,fi,bi,g))))
flags(['-O3'])
for x in F: go(x,F[x],8,40)
