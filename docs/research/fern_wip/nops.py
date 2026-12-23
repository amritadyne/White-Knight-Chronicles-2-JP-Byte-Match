import sys; sys.path.insert(0,'tools')
from common import load_functions, Original
import struct,os,collections
M=set(open(os.environ['S']+'/m_now.txt').read().split())
O=Original(); F=load_functions(); out=[]; C=collections.Counter()
for a,n in F.items():
    w=struct.unpack('>%dI'%(n//4),O.read(a,n))
    k=0
    for i in range(1,len(w)):
        if w[i]==0x60000000 and (w[i-1]>>26!=18 or not w[i-1]&1) and w[i-1]!=0x60000000: k+=1
    if k:
        d='%08x'%a in M; C[(a>>20,d)]+=1
        if not d: out.append((n,a,k))
for k in sorted({x[0] for x in C}): print(hex(k<<20),'matched',C[(k,True)],'unmatched',C[(k,False)])
out.sort(); open(os.environ["S"]+"/nopf.txt","w").write("\n".join("%08x %d"%(a,n) for n,a,k in out))
L=sorted(a for a,n in F.items() if a>=0x9f0000)
v=[]
for a,n in F.items():
    w=struct.unpack('>%dI'%(n//4),O.read(a,n))
    if any(w[i]==0x60000000 and (w[i-1]>>26!=18 or not w[i-1]&1) and w[i-1]!=0x60000000 for i in range(1,len(w))): v.append(a)
v.sort(); g=[]; 
for a in v:
    if g and a-g[-1][1]<0x8000: g[-1][1]=a; g[-1][2]+=1
    else: g.append([a,a,1])
print(' '.join('%x-%x:%d'%tuple(x) for x in g))
