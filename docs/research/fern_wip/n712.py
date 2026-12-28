import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n710 import *
B='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILLG '
for a,E,px,o in (('0104b6ac','char',0,'1\n#define XS_TIDY_CALL\n'),('0104e458','char',0,'2\n#define XS_TIDY_CALL\n'),('0102fb0c','u16',1,'1\n')):
  t,sy=mk(a,E,px=px,opt=B+o); print(a,run(a,sy,[(t,'x')],['-O2'])); open(S+'/lt_%s.cpp'%a,'w').write(t)
