# inl.py LO HI: unmatched functions that contain the body of a matched function (opcode n-gram containment)
import os,sys,re,subprocess,bat
S=os.environ['S']; lo,hi=int(sys.argv[1],16),int(sys.argv[2],16)
o=subprocess.run(['python3',S+'/un.py',sys.argv[1],sys.argv[2],'30','1000'],capture_output=True,text=True).stdout
U=[a for a in re.findall(r'\b(00[0-9a-f]{6}):\d+',o)]
M=[a for a in open(S+'/m_now.txt').read().split() if lo<=int(a,16)<hi]
def g(a):
    t=[re.sub(r'\br\d+\b','r',x) for x in bat.target(a)]
    t=[x for x in t if not re.match(r'(std|ld|stdu|mflr|mtlr|blr|mr|addi r,r,|clrldi r,r,32|nop|b(eq|ne|lt|gt|le|ge)?[lr]*\b)',x) and not re.match(r'(cmpwi)',x)]
    return {tuple(t[i:i+3]) for i in range(len(t)-2)}
G={}
for a in M:
    try: x=g(a)
    except Exception: continue
    if len(x)>=6: G[a]=x
from collections import Counter,defaultdict
ix=defaultdict(list); df=Counter()
for a,x in G.items():
    for k in x: ix[k].append(a)
for u in U:
    try: x=g(u)
    except Exception: continue
    c=Counter()
    for k in x:
        L=ix.get(k,())
        if len(L)<=40:
            for a in L: c[a]+=1
    b=[(n/len(G[a]),n,a) for a,n in c.items() if n>=5]
    b=[z for z in b if z[0]>=.5 or z[1]>=.5*len(x)]
    if b:
        z=max(b,key=lambda z:z[1]*z[0]); print('%s n=%d <- %s has %d share %.2f covers %.2f'%(u,len(x),z[2],len(G[z[2]]),z[0],z[1]/max(1,len(x))),flush=True)
