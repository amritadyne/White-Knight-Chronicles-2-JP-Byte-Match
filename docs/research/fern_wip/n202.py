import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00e6c6a8'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
o=re.search(r'  hkTransform& tr = t->tr;[^\n]*',x)[0]
C='tr.c[0] = T0.c[0]; tr.c[1] = T0.c[1]; tr.c[2] = T0.c[2]; tr.c[3] = T0.c[3];'
for pre,pt in (('const hkVector4& position = T0.c[3];','position'),('const hkVector4* pp = &T0.c[3];','(*pp)'),('','T0.c[3]'),('','tr3(const_cast<hkTransform&>(T0))')):
 for w in (0,1,2,3):
  if w==0: n=pre+' hkTransform& tr = t->tr; '+C
  elif w==1: n='hkTransform& tr = t->tr; '+C+' '+pre
  elif w==2: n=pre+' t->tr.c[0] = T0.c[0]; t->tr.c[1] = T0.c[1]; t->tr.c[2] = T0.c[2]; t->tr.c[3] = T0.c[3]; hkTransform& tr = t->tr;'
  else: n='hkTransform& tr = t->tr; { hkTransform* d = &tr; const hkTransform* s = &T0; d->c[0] = s->c[0]; d->c[1] = s->c[1]; d->c[2] = s->c[2]; d->c[3] = s->c[3]; } '+pre
  y=x.replace(o,'  '+n).replace('path.setSub4(input.to, T0.c[3])','path.setSub4(input.to, %s)'%pt)
  J.append((y,(pre[:10],w)))
  if w==0: J.append((y.replace('tr.c[3] = T0.c[3]','tr.c[3] = %s'%pt),(pre[:10],w,'pt')))
sy='fn_'+a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:12])
