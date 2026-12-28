import os,sys; sys.path.insert(0,os.environ['S'])
from kp import *
for a,sy in (('00c728f8','_ZN10T_%sD0Ev'),('00c72cd8','_ZN10T_%sD1Ev')):
  x=open(S+'/x9_%s.cpp'%a).read(); q='Q_%s q1, q2, q3;'%a; assert q in x
  J=[(x.replace(q,'int w; '+q),0)]; R=run(a,sy%a,J,['-O3']); keep(a,sy%a,'o3',R,J)
