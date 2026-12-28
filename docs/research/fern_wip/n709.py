import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from kp import run
for a,f in (('0102dda8','gi_0102dda8'),('0102fb0c','lt_0102fb0c'),('01031774','near_01031774_4')):
  t=open(S+'/%s.cpp'%f).read(); y=re.search(r'// as \.(\S+)',t); y=y.group(1) if y else '_Z11fn_01031774PK11Co_01031774PKtS3_S3_S3_'
  J=[(t,'o')]
  t2=t.replace('#include "wkc2_xstring.h"','#include "wkc2_xstring.h"\ntypedef char ck_[sizeof(wchar_t) == 2 ? 1 : -1];')
  t2=re.sub(r'typedef u16 E;','typedef wchar_t E;',t2); y2=y.replace('PKt','PKw')
  r=run(a,y,J,['-O2']); r=run(a,y2,[(t2,'w')],['-O2']); open(S+'/w_%s.cpp'%a,'w').write(t2); print(a,r)
