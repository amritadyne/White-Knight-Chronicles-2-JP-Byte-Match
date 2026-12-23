# flips the return type of unused-result calls in the collected near misses: void -> int, int -> void
import os,re,sys
sys.path.insert(0,os.environ['S'])
from tr1 import A,S
import sweep
from concurrent.futures import ThreadPoolExecutor
D=re.compile(r'(?:\bvirtual (?:void|int|bool|u32) \w+\((?:[^()]|\([^)]*\))*\)|(?<![\w*] )(?<!inline )(?<!\) )\b(?:void|int|bool|u32) fn_[0-9a-f]{8}\((?:[^()]|\([^)]*\))*\))(?= *(?:const)? *(?:throw\(\))? *;)')
def V(s):
    ds=[m for m in D.finditer(s)]; r=[]
    def fl(t): return re.sub(r'\bvoid(?= (?:\w+)\()','int',t,count=1) if re.match(r'(?:virtual )?void',t) else re.sub(r'\b(?:int|bool|u32)(?= (?:\w+)\()','void',t,count=1)
    u=[]
    for m in ds:
        nm=re.search(r'(\w+)\($',m[0][:m[0].index('(')+1])[1]
        if len(re.findall(r'\b'+nm+r'\(',s))<2: continue
        if 'throw' in s[m.end():m.end()+12]: continue
        u.append(m)
    for m in u[:14]: r.append((re.search(r'(\w+)\(',m[0])[1],s[:m.start()]+fl(m[0])+s[m.end():]))
    vs=[m for m in u if re.match(r'(?:virtual )?void',m[0])]
    if len(vs)>1:
        t=s
        for m in reversed(vs): t=t[:m.start()]+fl(m[0])+t[m.end():]
        r.append(('all',t))
    return r
if __name__=='__main__':
    done=set(open(S+'/m_now.txt').read().split()); sweep.flags(['-O3'])
    ks=sorted(k for k in A if k not in done); lo,hi=map(int,sys.argv[1:3]); print(len(ks),flush=True)
    for k in ks[lo:hi]:
        L=[(l,s) for s,l in A[k].items()][-50:]
        with ThreadPoolExecutor(4) as p:
            b=sorted(p.map(sweep.one,[(k,800+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda x:x[0])
            c=[(x[1]+':'+n,t) for x in b[:2] for n,t in V(dict(L)[x[1]])]
            r=sorted(p.map(sweep.one,[(k,900+i,l,s) for i,(l,s) in enumerate(c)]),key=lambda x:x[0])
        if r and r[0][0]<b[0][0]: print(k,b[0][0],'->',r[0][0],r[0][1],flush=True)
        if r and r[0][0]==0: sweep.keep(r[0][2],k); print('KEPT',k,flush=True)
