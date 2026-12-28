import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n902 import *
OX=['','#define XS_DTJ\n','#define XS_DTK\n','#define XS_DTD\n','#define XS_DTIN\n','#define XS_LENT\n']
if __name__=='__main__':
  J=[]
  for g_ in (0,1):
   for uf in (0,1,2):
    for pf in (0,2):
     for st in range(4):
      for q in ('','#define XS_AIG __attribute__((always_inline))\n'):
       J.append((mk((1,g_,1,0,0,uf,pf,st),q+OPN),'g%d u%d p%d s%d %s'%(g_,uf,pf,st,q[8:14])))
  for o in OX: 
    for m2 in ('XS_MY2 2','XS_MY2'): J.append((mk((1,1,1,0,0,1,0,0),o+OPN.replace('XS_MY2',m2)),'o'+o[8:14]+m2))
  r=run(NA,YR,J,['-O2']); print([x[:2] for x in r][:40]); open(S+'/w_pm.cpp','w').write(J[r[0][2]][0])
