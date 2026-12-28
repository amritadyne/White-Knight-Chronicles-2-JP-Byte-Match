import ins26; from ins26 import *
X.clear()
T3='t = (u16*)(ta + pos * 2); '+mv('t')
K3={'a':'u16* t = indices(); u32 ta = (u32)t; u32 key = e->key; u32 m = n(); u32 pos = 0;','b':'u32 ta = (u32)block->base + table; u16* t = (u16*)ta; u32 key = e->key; u32 m = n(); u32 pos = 0;','c':'u16* t = indices(); u32 key = e->key; u32 m = n(); u32 ta = (u32)t; u32 pos = 0;'}
Mx={'-':[], 'le':[('if (m >= pos) {','if (pos <= m) {')],'n':[('if (m >= pos) {','if (n() >= pos) {')],'mm':[('if (m >= pos) {','if (m >= pos) {')]}
if __name__=='__main__':
    for o in K3:
        for f in (('y','yy','-'),('y','y','k'),('-','g','-')):
            for m in ('nn','eq','-','c3'):
                for l in ('a','u','nx'):
                    for u in ('r','-'):
                        try: X[o,f,m,l,u]=rp(base(*f),(HD0,K3[o]),(T1,T3),(L,KL[l]),*UPF[u],*NN[m])
                        except AssertionError as e: pass
    for q in ('le','n'):
        for f in (('y','yy','-'),('y','y','k')):
            for i in ('l','b1'):
                for l in ('a','u'):
                    X[q,f,i,l]=rp(base(*f),(T1,IN2[i]),(L,KL[l]),*UPF['r'],*NN['nn'],*Mx[q])
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(st,X),key=lambda z:(z[0],z[3]!='AI'))
    print(len(Z))
    for z in Z[:9]: print(*z)
    if Z[0][0]==0: open(S+'/bd4e.cpp','w').write(X[Z[0][1]])
