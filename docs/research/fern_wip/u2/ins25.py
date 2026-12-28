import sys; P3=int(sys.argv[1]) if len(sys.argv)>1 else 0; sys.argv=['x']
import ins24; from ins24 import *
HD0='u16* t = indices(); u32 key = e->key; u32 m = n(); u32 pos = 0;'
assert s7.count(HD0)==1
KO={'-':HD0,'a':'u32 key = e->key; u16* t = indices(); u32 m = n(); u32 pos = 0;','b':'u32 m = n(); u16* t = indices(); u32 key = e->key; u32 pos = 0;','c':'u32 pos = 0; u16* t = indices(); u32 key = e->key; u32 m = n();','d':'u32 m = n(); u32 key = e->key; u16* t = indices(); u32 pos = 0;','e':'u32 key = e->key; u32 m = n(); u16* t = indices(); u32 pos = 0;','f':'u16* t = indices(); u32 m = n(); u32 key = e->key; u32 pos = 0;','g':'u16* t = indices(); const u32& key = e->key; u32 m = n(); u32 pos = 0;'}
NN={'nn':[('pos = 0; if (m != 0)','pos = 0; if (n() != 0)')],'-':[],'nn2':[('if (m != 0)','if (n() > 0)')],'eq':[('if (m != 0)','if (used.count != 0)')],'c3':[(UC,'upper(block->base, t, n(), key)')],'nc':[('if (m != 0)','if (n() != 0)'),(UC,'upper(block->base, t, n(), key)')]}
KL={'a':FM['a'],'u':IL2['u'],'nx':IL2['nx'],'n2':'for (u32 i = 0; (int)i < size - 1; i++) { reset(e); cache_entry* p = e++; p->next = index(e); }','n3':'for (u32 i = 0; (int)i < size - 1; i++, e++) { reset(e); e->next = index(e + 1); }'}
if __name__=='__main__':
    G=list(itertools.product(('l','q3','-','q','q2'),UPF,NN,KO,(('y','yy','-'),('y','y','k'),('-','g','-'),('z','yy','-')),('-','d'),KL)); random.Random(7).shuffle(G); print(len(G)); G=G[P3*330:(P3+1)*330]
    X.clear()
    for i,u,m,o,f,j,l in G:
        try: X[i,u,m,o,f,j,l]=rp(base(*f),(HD0,KO[o]),(T1,IN2.get(i,T1)),(L,KL[l]),(T2,INI[j]),*UPF[u],*NN[m])
        except AssertionError: pass
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(st,X),key=lambda z:((z[0],z[3]!='AI')))
    print(len(Z))
    for z in Z[:7]: print(*z)
    if Z[0][0]==0: open(S+'/bd4e.cpp','w').write(X[Z[0][1]])
