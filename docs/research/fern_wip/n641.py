import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n640,aisr; from n640 import *
J=[]
for v in ('jr00','ir00'):
  t=dict((n,x) for x,n in JD)[v]
  for n in range(0,1000,16): J.append((aisr.app(t,(), '',n),v+'_%d'%n))
r=shape(a,sy,J,['-O2']); g={}
for d,n,i in r:
    if d>9000: print(n[:300]); break
    nn,ln=n.split(':'); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
for k in sorted(g,key=lambda k:k[1])[:16]: print(k,min(g[k]),max(g[k]),len(g[k]))
open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0])
