import sys,pickle,glob,re; sys.path.insert(0,'tools'); from common import *
S='/tmp/claude-0/s/551377546439/scratchpad/'; Z=load_functions(); m={l[:8] for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
D={}
for i in glob.glob(S+'lat*.pkl'): D.update(pickle.load(open(i,'rb')))
def args(c,i):
    d=0;p=i;out=[]
    for j in range(i,len(c)):
        if c[j]=='(': d+=1
        elif c[j]==')':
            if d==0: out.append(c[p:j]); return out,j
            d-=1
        elif c[j]==',' and d==0: out.append(c[p:j]); p=j+1
    return out,len(c)
from collections import Counter
A=Counter(); L={}; ex=[]
for a,v in D.items():
    if '%08x'%a in m: continue
    c=v[1]; n=0
    for x in re.finditer(r'FIELD\(',c):
        q,_=args(c,x.end())
        if len(q)!=3: continue
        y=re.search(r'\+ \(int\)\((.*) \+ (\d+)\)$',q[1].strip())
        if y and int(y.group(2))>=16 and q[2].strip().isdigit():
            n+=1; A[int(y.group(2))%16]+=1; ex.append((Z[a],a,q[0],q[1].strip()[:150],q[2]))
    if n: L[a]=n
print(len(L),A.most_common()); ks=sorted(L,key=lambda a:Z[a]); open(S+'n17.lst','w').write('\n'.join('%08x'%a for a in ks)+'\n')
print([sum(Z[a]<=n for a in L) for n in (128,256,400,600,1000)]); ex.sort()
seen=set()
for e in ex:
    if e[1] in seen: continue
    seen.add(e[1])
    if len(seen)%12==1: print('%d %08x %s %s,%s'%e)
