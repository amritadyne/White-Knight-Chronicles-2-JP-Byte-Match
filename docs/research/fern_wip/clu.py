import os,re,bat,collections,pickle
from bls import F
S=os.environ['S']
M=set(open(S+'/m_new.txt').read().split())
U=[a for a in sorted('%08x'%x if isinstance(x,int) else x for x in F) if int(a,16)>=0xa1ff20 and a not in M]
FF={('%08x'%k if isinstance(k,int) else k):v for k,v in F.items()}
U=[a for a in U if 120<=FF[a]<=6000]
print(len(U),sum(FF[a] for a in U))
G={}
for a in U:
    try: I=bat.target(a)
    except Exception: continue
    m=[re.sub(r'\br\d+\b','r',re.sub(r'\bv\d+\b','v',re.sub(r'\bf\d+\b','f',x.split('>')[0]))) for x in I]
    m=[re.sub(r'\d+\(r\)','(r)',x) for x in m]
    G[a]=set(tuple(m[i:i+5]) for i in range(len(m)-4))
inv=collections.defaultdict(list)
for a,g in G.items():
    for t in g: inv[t].append(a)
E=collections.Counter()
for t,l in inv.items():
    if 2<=len(l)<=8:
        for i in range(1,len(l)):
            for j in range(i): E[l[j],l[i]]+=1
P={a:a for a in G}
def f(x):
    while P[x]!=x: P[x]=P[P[x]]; x=P[x]
    return x
for (x,y),n in E.items():
    if n>=0.6*min(len(G[x]),len(G[y])) and n>=0.45*max(len(G[x]),len(G[y])): P[f(x)]=f(y)
C=collections.defaultdict(list)
for a in G: C[f(a)].append(a)
L=sorted((c for c in C.values() if len(c)>1),key=lambda c:-len(c)*min(2000,FF[c[0]]))
best={}
for l in open(S+'/best.txt'):
    p=l.split()
    if len(p)>=2: 
        m=re.search(r'00[0-9a-f]{6}',l)
        if m: best[m[0]]=l.split()[1] if l.split()[1].isdigit() else '?'
for c in L: print(len(c),' '.join('%s:%d%s'%(a[2:],FF[a],'~'+best[a] if a in best else '') for a in c[:14]))
