import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632,n633; from n633 import *
J=[]
for dt in 'ij':
  for ks in ('z','za','zaepcn'):
    n632.DT={dt:ai(BASE[dt],ks)}
    t,sy=mb('b','u32',dt)
    for n in range(200,900,8 if dt=='i' else 8): J.append((pad(t,n),'_'.join((dt,ks,str(n)))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    nn,ln=n.split(':'); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:26]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0])
