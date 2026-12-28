import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n850 import *
TT='#define XS_FILLG 1\n#define XS_TIDY_CALL\n'
if __name__=='__main__':
  J=[(nar((3,4,6,8,9),TT),'x')]
  r=run(AN,YN,J,['-O2']); print([x[:2] for x in r][:8]); open(S+'/ng_%s.cpp'%AN,'w').write(J[r[0][2]][0])
