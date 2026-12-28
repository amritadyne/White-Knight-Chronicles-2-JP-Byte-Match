import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632,n633; from n633 import *
J=[]
for dt in 'ij':
  for ks in ('z','za','zae','zaep','zaepcn'):
    n632.DT={dt:ai(BASE[dt],ks)}
    t,sy=mb('b','u32',dt)
    for n in range(0,900,30): J.append((pad(t,n),'_'.join((dt,ks,str(n)))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:24]); open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0])
