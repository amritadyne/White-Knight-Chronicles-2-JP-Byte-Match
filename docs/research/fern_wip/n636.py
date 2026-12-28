import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632,n633; from n633 import *; from aih import aih
J=[]
for dt in 'ij':
    n632.DT={dt:aih(BASE[dt])}
    t,sy=mb('b','u32',dt)
    for n in list(range(400,1100,8)): J.append((pad(t,n),'_'.join((dt,'A',str(n)))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    if d>9000: print(n[:300]); break
    nn,ln=n.split(':'); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:26]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0])
