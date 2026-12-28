import os
import re
import famlib; from famlib import *
def meth(s,name):  # text span of an inline member (brace matched) starting on its own line
    m=re.search(r'\n( +(?:static )?[\w\*]+(?: \w+)*[ \*]+%s\()'%name,s); i=m.start(1); j=s.index('{',i); d=0
    while 1:
        d+=(s[j]=='{')-(s[j]=='}'); j+=1
        if d==0: return i,j
def swapin(dst,src,names):
    for n in names:
        i,j=meth(dst,n); a,b=meth(src,n); dst=dst[:i]+src[a:b]+dst[j:]
    return dst
s57=swapin(open(S+'/n5754.cpp').read(),s6,['find','upper','insert_index'])
s57=s57.replace('    void insert_index(','    '+R0+'\n    void insert_index(',1)
AX5=[INS2,UPF,NN,KA,FF,('-',),('-',),{'-':0},{'-':0},ACC]
def src5(k,base_=None):
    i,u,m,o,f,j,l,s_,r_,ac=k; a,z,q=f
    if (i=='A')!=(o=='A'): return None
    try: return rp(base_ or s57,(F1,A1[a]),(F2,A2[z]),('if (e->key == key) {',OR[q][0]),('if (e->key > key) {',OR[q][1]),(HD0,KA[o]),(T1,INS2[i]),*UPF[u],*NN[m],*ACC[ac])
    except AssertionError: return None
CFL=['-O2']; PLAT=int(os.environ.get('PLAT','0'))
def climb5(a,name,mk,ax,starts,secs,seed=1):
    T=bat.target(a); rnd=random.Random(seed); t=time.time(); D={}
    def g(k):
        s=mk(k)
        if s is None: return 9999,k
        r=compf(name,abs(hash((k,a)))%10**9,s,CFL); return (9999 if r=='x' else bat.sc(T,r[1])),k
    import ast
    pf=S+'/b5_%s.txt'%a; J=set(starts)
    if os.path.exists(pf): J|={k for k in map(ast.literal_eval,open(pf)) if len(k)==len(ax)}
    while J:
        with ThreadPoolExecutor(4) as ex:
            for v,k in ex.map(g,sorted(J,key=str)): D[k]=v
        if min(D.values())==0 or time.time()-t>secs: break
        R0_=sorted((v,rnd.random(),k) for k,v in D.items()); lim_=R0_[0][0]+PLAT; R0_=[x for x in R0_ if x[0]<=lim_] if PLAT and sum(x[0]<=lim_ for x in R0_)>40 else R0_; (rnd.shuffle(R0_) if PLAT else 0); B=[b[2] for b in R0_[:8]]+([b[2] for b in rnd.sample(R0_[:80],min(6,len(R0_)))] if len(R0_)>30 else []); J=set(); tr=0
        while len(J)<80 and tr<5000:
            tr+=1; k=list(rnd.choice(B))
            for _ in range(rnd.choice((1,1,2,2,3,4))):
                x=rnd.randrange(len(ax)); k[x]=rnd.choice(list(ax[x]))
            if len(ax)>=10 and len(ax)<16 and ax[0] is INS2 and (k[0]=='A')!=(k[3]=='A'): k[0]=k[3]='A'
            k=tuple(k)
            if k not in D: J.add(k)
    B=sorted((v,str(k),k) for k,v in D.items()); open(pf,'w').write('\n'.join(repr(b[2]) for b in B[:30])+'\n'); print(a,len(D),[(b[0],b[2]) for b in B[:3]],flush=True)
    if B and B[0][0]<9999: open(S+'/fam_%s_%03d.cpp'%(a,B[0][0]),'w').write(mk(B[0][2]))
    else: print(famlib.ERR[-1] if hasattr(famlib,'ERR') else '')
    return B
S5=[(k[0],k[1],k[2],k[3],k[4],'-','-','-','-',k[9]) for k in (('A','r','nn','A',('y','yy','-'),'-','a','-','-','ref'),('b1','ia','c3','c',('y','yy','k'),'d','u','-','-','ref'),('b2','m4','nc','e',('y','yy','k'),'-','u','ref','kv','val'))]
if __name__=='__main__':
    climb5('00bf5754','00bf5754',src5,AX5,S5,60)
