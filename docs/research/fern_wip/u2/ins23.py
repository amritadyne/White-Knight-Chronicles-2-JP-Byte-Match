import sys; part2=int(sys.argv[1]) if len(sys.argv)>1 else 0; sys.argv=['x']
import ins22; from ins22 import *
IL2={'a':FM['a'],'b':FM['b'],'d':FM['d'],'u':'for (u32 i = 0; int(i) < int(size) - 1; ++i) { %s }'%B,'nx':'for (u32 i = 0; (int)i < size - 1; i++) { cache_entry* p = e; reset(p); e++; p->next = index(e); }'}
if __name__=='__main__':
    G=list(itertools.product(MM,UPF,IL2,FF,IS,('-','d'))); random.Random(6).shuffle(G); print(len(G)); G=G[part2*300:(part2+1)*300]
    X.clear()
    for m,u,l,f,i,j in G:
        try: X[m,u,l,f,i,j]=rp(base(*f),(T1,INS[i]),(T2,INI[j]),(L,IL2[l]),*UPF[u],*MM[m])
        except AssertionError as e: pass
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(st,X),key=lambda z:(z[0]))
    for z in Z[:12]: print(*z)
    if Z[0][0]==0: open(S+'/bd4e.cpp','w').write(X[Z[0][1]])
