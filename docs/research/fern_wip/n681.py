import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n680 import *
lo,hi,st=map(int,os.environ.get('R','200,760,10').split(','))
J=[]
for dv in 'jxkD':
 for ks in ('','p','zap'):
  t,sy=mk(a,'u16','01034b60','double&',bd('E','0',"s.at(k) - Z + '0'",'0'),h=R(ai(DV[dv],ks)),X=X)
  for n in range(lo,hi,st): J.append((pad(t,n),dv+ks+'_%d'%n))
r=go(a,sy,J,16); print(run(a,sy,[J[x[2]] for x in r[:30]],['-O2'])[:2])
