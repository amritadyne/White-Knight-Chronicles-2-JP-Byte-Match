import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n790 import *
o=OO+'#define XS_DTJ\n#define XS_TDW 3\n#define XS_TIDY_CALL\n'
J=[(nar(o,n,uf=UFS['c']),str(n)) for n in range(212,272,4)]
r=run(AN,SN,J,['-O2']); z=sorted(int(x[1]) for x in r if x[0]==0); print(r[0][:2],z)
open(S+'/t7.cpp','w').write([t for t,n in J if int(n)==z[len(z)//2]][0])
