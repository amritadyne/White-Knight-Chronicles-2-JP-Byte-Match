import os,re,bat,collections
from bls import F
S=os.environ['S']; M=set(open(S+'/m_new.txt').read().split())
FF={('%08x'%k if isinstance(k,int) else k):v for k,v in F.items()}
G={}
def sh(a):
    I=bat.target(a)
    m=[re.sub(r'\b[rfv]\d+\b',lambda k:k[0][0],x.split('>')[0]) for x in I]
    m=[re.sub(r'-?\d+\(r\)','(r)',x) for x in m]; m=[re.sub(r'(addi r,r|mulli r,r|addi r,r),-?\d+',r'\1,N',x) for x in m]
    return set(tuple(m[i:i+4]) for i in range(len(m)-3))
for a in FF:
    if int(a,16)>=0xa1ff20 and 100<=FF[a]<=4000:
        try: G[a]=sh(a)
        except Exception: pass
inv=collections.defaultdict(list)
for a,g in G.items():
    for t in g: inv[t].append(a)
out=[]
for a,g in G.items():
    if a in M: continue
    c=collections.Counter()
    for t in g:
        l=inv[t]
        if len(l)<400:
            for b in l:
                if b!=a and b in M: c[b]+=1
    r=sorted(((n/len(g|G[b]),b) for b,n in c.most_common(12)),reverse=True)[:2]
    if r: out.append((r[0][0],a,FF[a],r))
out.sort(reverse=True)
with open(S+'/nnm.txt','w') as f:
    for s,a,z,r in out: f.write('%.2f %s %d %s\n'%(s,a,z,' '.join('%s:%.2f'%(b,x) for x,b in r)))
print(len(out))
