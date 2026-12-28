# famlib: model of the cache insert as axes; climb(target, transform, seconds)
import sys,time,pickle; AA=sys.argv[1:]; sys.argv=['x','0']
import fam; from fam import *
# more forms for the address in the scan of equal keys
K2=lambda e:'entry_of(base, %s)->key != key'%e
def up(b): return '{ '+fnd+b+' }'
UPF=dict(UPF)
MU={'m1':up('if (at < count) { pos = at + 1; u16* p = t + pos; while (count > pos) { if (%s) break; pos++; p++; } } return pos;'%K2('*p')),
'm2':up('if (at < count) { pos = at + 1; while (count > pos) { u16 n = t[pos]; if (%s) break; pos++; } } return pos;'%K2('n')),
'm3':up('if (at < count) { pos = at + 1; while (count > pos) { cache_entry* e = entry_of(base, t[pos]); if (e->key != key) break; pos++; } } return pos;'),
'm4':up('if (at < count) { pos = at + 1; while (count > pos) { if (%s) break; ++pos; } } return pos;'%K2('*(u16*)((u32)t + pos * 2)')),
'm5':up('if (at < count) { pos = at + 1; while (pos < count) { if (%s) break; ++pos; } } return pos;'%K2('t[pos]')),
'm6':up('if (at < count) { pos = at + 1; while (count > pos) { if (%s) break; ++pos; } } return pos;'%K2('*(u16*)(pos * 2 + (u32)t)')),
'm7':up('if (at < count) { pos = at + 1; while (count > pos && entry_of(base, t[pos])->key == key) pos++; } return pos;'),
'm8':up('if (at < count) { u32 i = at + 1; while (count > i) { if (%s) break; i++; } pos = i; } return pos;'%K2('*(u16*)((u32)t + i * 2)')),
'm9':up('if (at < count) { u32 i = at + 1; u32 b = (u32)t; while (count > i) { if (%s) break; i++; } pos = i; } return pos;'%K2('*(u16*)(b + i * 2)'))}
for k,v in MU.items():
    UPF[k]=[(UB,v)]; UPF[k+'r']=[(UB,v),(UP,UP.replace('u32 count','const u32& count'))]
INS2=dict(IN2); INS2['A']=T3
FF=[(a,z,o) for a in A1 for z in A2 for o in OR if o!='r' and not(z=='yy' and a=='-')]
AX=[INS2,UPF,NN,KA,FF,('-','d'),LF,SETQ,RQ,ACC]
def src3(k,post):
    i,u,m,o,f,j,l,s_,r_,ac=k
    if (i=='A')!=(o=='A'): return None
    try: s=rp(base(*f),(HD0,KA[o]),(T1,INS2[i]),(L,LF[l]),(T2,INI[j]),*UPF[u],*NN[m],*SETQ[s_],*RQ[r_],*ACC[ac])
    except AssertionError: return None
    return post(s)
def climb(a,post,starts,secs=50,seed=1,save=None):
    T=bat.target(a); rnd=random.Random(seed); t=time.time(); D={}
    def g(k):
        s=src3(k,post)
        if s is None: return 9999,k
        r=compf('00bd4e7c',abs(hash((k,a)))%10**9,s,['-O2']); return (9999 if r=='x' else bat.sc(T,r[1])),k
    cur=[k for k in starts]; first=True
    while time.time()-t<secs:
        J=set()
        if first: J=set(cur); first=False
        else:
            B=sorted((v,str(k),k) for k,v in D.items())[:8]; B=[b[2] for b in B]; tr=0
            while len(J)<80 and tr<5000:
                tr+=1; k=list(rnd.choice(B))
                for _ in range(rnd.choice((1,1,2,2,3))):
                    x=rnd.randrange(len(AX)); k[x]=rnd.choice(list(AX[x]))
                if (k[0]=='A')!=(k[3]=='A'): k[0]=k[3]='A'
                k=tuple(k)
                if k not in D: J.add(k)
        if not J: break
        with ThreadPoolExecutor(4) as ex:
            for v,k in ex.map(g,sorted(J,key=str)): D[k]=v
        if min(D.values())==0: break
    B=sorted((v,str(k),k) for k,v in D.items()); print(a,len(D),[(b[0],b[2]) for b in B[:2]],flush=True)
    if B[0][0]<9999: open(S+'/fam_%s_%03d.cpp'%(a,B[0][0]),'w').write(src3(B[0][2],post))
    return B
u8t=lambda s:s.replace('typedef u32 resource_ref','typedef u8 resource_ref')
