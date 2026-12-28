import sys; part=int(sys.argv[1]) if len(sys.argv)>1 else 0; sys.argv=['x']
import itertools
from ins18 import *
import random
HD6='u32 m = n();'; UC='upper(block->base, t, m, key)'
MM={'-':[],'cl2':[(HD6,'u16 count = n(); u32 m = count;')],'old':[(HD6,'u16 count = used.count; u32 m = count;')],'cl3':[(HD6,'const u32 m = used.count;')],'c3':[(UC,'upper(block->base, t, n(), key)')],'nn':[('u32 pos = 0; if (m != 0)','u32 pos = 0; if (n() != 0)')],'u16c':[(HD6,'u32 m = used.count;')],'c2':[(HD6,'u16 count = n(); u32 m = count;'),(UC,'upper(block->base, t, count, key)')]}
UPF={'-':[],'i1':[(UB,U['i1'])],'i3':[(UB,U['i3'])],'i6':[(UB,U['i6'])],'r':[(UP,UP.replace('u32 count','const u32& count'))],'i1r':[(UB,U['i1']),(UP,UP.replace('u32 count','const u32& count'))],'i9':[(UB,U['i9'])],'ia':[(UB,U['ia'])]}
IL={k:FL_[k] for k in('do','do2','do3')}
FF=[('y','yy','-'),('y','y','k'),('-','-','-'),('-','g','-'),('w','y','k'),('z','yy','-'),('y','yy','k')]
IS=['-','l']
if __name__=='__main__':
    G=list(itertools.product(MM,UPF,IL,FF,IS)); random.Random(5).shuffle(G); print(len(G)); G=G[part*330:(part+1)*330]
    X.clear()
    for m,u,l,f,i in G:
        try: X[m,u,l,f,i]=rp(base(*f),(T1,INS[i]),(L,IL[l]),*UPF[u],*MM[m])
        except AssertionError as e: pass
    with ThreadPoolExecutor(4) as ex:
        for z in sorted(ex.map(st,X),key=lambda z:(z[0]))[:14]: print(*z)
