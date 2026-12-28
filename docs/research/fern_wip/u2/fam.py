# fam.py PART: random grid of the cache insert, every variant scored against all members of the same value type
import sys,pickle; PP=int(sys.argv[1]); TY=sys.argv[2] if len(sys.argv)>2 else 'u32'; ONLY=sys.argv[3:] ; sys.argv=['x']
import ins27; from ins27 import *
MEM=ONLY or ['00bd69dc','00c097ec','00053fbc','00055504','00057334','005199a0','00be8d74']; TT={a:bat.target(a) for a in MEM}
KA=dict(KO); KA.update({'A':K3['a']})
SETQ={'-':[],'s2':[('e->set(key, *v);','e->set2(key, *v);')]}
SETQ['ref']=[('void set(u32 k, resource_ref v)','void set(u32 k, const resource_ref& v)')]; SETQ['ref2']=[('void set(u32 k, resource_ref v) { key = k; value = v; }','void set(u32 k, const resource_ref& v) { value = v; key = k; }')]
RQ={'-':[],'rq':[(RS,RR['q'])],'kv':[(RS,'void reset(cache_entry* e) { e->key = 0; e->value = none; e->next = 0; e->at = 0; }')]}
LF=dict(KL); LF['for']=I+' '+B+' }'
ACC={'ref':[],'val':[(R0,'u16 n() const { return used.count; }')],'u32':[(R0,'u32 n() const { return used.count; }')]}
if __name__=='__main__':
    INS2=dict(IN2); INS2['A']=T3
    ax=(list(INS2),UPF,NN,KA,FF,('-','d'),LF,SETQ,RQ,ACC); rnd=random.Random(100+PP); X.clear(); n=0
    while len(X)<330 and n<3000:
        n+=1; k=tuple(rnd.choice(list(a)) for a in ax); i,u,m,o,f,j,l,s_,r_,ac=k
        if (i=='A')!=(o=='A'): continue
        try: X[k]=rp(base(*f),(HD0,KA[o]),(T1,INS2[i]),(L,LF[l]),(T2,INI[j]),*UPF[u],*NN[m],*SETQ[s_],*RQ[r_],*ACC[ac]).replace('typedef u32 resource_ref','typedef %s resource_ref'%TY)
        except AssertionError: pass
    def g(k):
        r=compf('00bd4e7c',hash(k)%10**8,X[k],['-O2'])
        return k,({} if r=='x' else {a:bat.sc(TT[a],r[1]) for a in MEM})
    with ThreadPoolExecutor(4) as ex: Z=list(ex.map(g,X))
    for a in MEM:
        z=sorted((d[a],str(k)) for k,d in Z if d)[:3]
        for v,k in z: print(a,v,k)
        k=next(k for k in X if str(k)==z[0][1]); p=S+'/fam_%s_%03d.cpp'%(a,z[0][0]); open(p,'w').write(X[k])
