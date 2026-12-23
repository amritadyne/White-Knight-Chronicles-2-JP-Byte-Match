# remaining unmatched functions in the -O3 ranges grouped by masked shape; args: maxsize [callee...]
import re,os,struct,sys,collections
from chain import words,FS
S=os.environ['S']; done=set(re.findall(r'[0-9a-f]{8}',open(S+'/m_now.txt').read()))
G=collections.defaultdict(list)
for a,s in FS.items():
    if not (0xae88ac<=a<0xb8b000 or 0xc5f000<=a<0x1016000) or '%08x'%a in done or s>int(sys.argv[1]) or s<8: continue
    w=words(a,s//4)
    if not w: continue
    k=tuple((x>>26, (x>>1&0x3ff) if x>>26 in(31,63,4) else 0) for x in w)
    c=[]
    for i,x in enumerate(w):
        if x>>26==18 and x&3==1:
            t=x&0x3fffffc; t-=0x4000000 if t&0x2000000 else 0; c.append('%x'%(a+4*i+t))
    if len(sys.argv)>2 and not set(c)&set(sys.argv[2:]): continue
    G[k].append('%08x'%a)
g=sorted(G.values(),key=lambda l:-len(l)*FS[int(l[0],16)])
print(sum(map(len,g)),len(g))
for l in g:
    if len(l)>1: print(FS[int(l[0],16)],len(l),*l[:12])
