from rf1 import *
import tryd,re,itertools
s=open(S+'/u2/efd8.cpp').read()
def w(b): return re.sub(r'Sb\(\) \{[^}]*\}','Sb() { %s }'%b,s)
st={k:'m_%d = 0;'%k for k in (52,56,32,36,44,48)}
O=[(56,52,32,36,44,48),(32,36,44,48,52,56),(48,52,56,32,36,44),(48,56,52,32,36,44),(44,48,52,56,32,36),(56,32,52,36,44,48),(56,32,36,44,48,52),(32,52,56,36,44,48)]
V=[w(' '.join(st[k] for k in o)) for o in O]
r=tryd.score('00b2efd8',V); print([x[0] for x in r])
v=V[min(range(8),key=lambda i:r[i][0])]
W=[v]; open(S+'/u2/efd8b.cpp','w').write(v)
for f in (['-O2','-fno-exceptions'],['-O3'],['-O2','-fno-strict-aliasing'],['-O2','-fno-reorder-blocks'],['-O2','-fno-guess-branch-probability'],['-Os'],['-O1']):
  x=tryd.score('00b2efd8',[v],f)[0]; print(f,x[0])
x=tryd.score('00b2efd8',[v])[0]; print('; '.join(x[1])[:900])
