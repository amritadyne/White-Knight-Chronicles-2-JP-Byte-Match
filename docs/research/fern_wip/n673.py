import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n671 import *
a='01037248'; J=[]
for dv in 'jxkD':
   for ks in ('','za'):
    t,sy=mk(a,'u16','01034b60','Bs<E>&',BB['0'],h=ai(DV[dv],ks))
    for n in range(734,810): J.append((pad(t,n),dv+ks+'_%d'%n))
r=go(a,sy,J,8); print(run(a,sy,[J[x[2]] for x in r[:30]],['-O2'])[:2])
