import sys,struct,collections; sys.path.insert(0,'tools')
from common import *
F=load_functions(); o=Original(); m={int(l,16) for l in open('build/heron/b')}|{int(f[:8],16) for f in __import__('os').listdir('build/try/ti/done')}
S=set(F); C=collections.defaultdict(list); D=collections.Counter()
for a,s in F.items():
    if a>=0xa1ff20 or a in m or s>int(sys.argv[1]): continue
    w=struct.unpack('>%dI'%(s//4),o.read(a,s)); c=collections.Counter(); l=0
    for i,x in enumerate(w):
        if x>>26==18 and x&1:
            t=(x&0x3fffffc); t-= (t&0x2000000)<<1; c[a+4*i+t]+=1
        elif x&0xfc000000==0x48000000 or x>>26==16: l+=1
    for t in c: C[t].append((s,a,c[t],l))
for t,L in sorted(C.items(),key=lambda x:-len(x[1]))[:int(sys.argv[2])]: print('%08x'%t,len(L),' '.join('%08x:%d'%(a,s) for s,a,_,_ in sorted(L)[:14]))
