import sys; sys.argv=['x','1']
import fac,shutil,bat; from fac import S,itertools
K=[(4,0,0,2,0,1,3),(4,0,1,1,0,5,0),(4,0,1,1,1,2,6)]+[(4,0,c,i,r,b,d) for c in (0,1) for i in (0,2) for r in (0,1) for b in range(4) for d in range(5)]
for a in ('00be1120','00be1474','00be192c','00be1c88','00be1fe0','00be233c','00be2694','00be2ad8','00be2cd4','00bdf03c','00be0924','00be0d20'):
    N=1 if len(bat.target(a))<110 else 2
    R=fac.run(a,N,J=list(K))
    if R[0][0]==0: shutil.copy(S+'/fac_%s.cpp'%a,S+'/qout/sg_%s.cpp'%a)
