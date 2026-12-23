import os,sys,struct,re,collections
S=os.environ['S']; sys.path.insert(0,'tools'); sys.path.insert(0,'tools/research'); sys.argv=['x']
from shape_scan import fs
from common import Original
o=Original(); now=set(open(S+'/m_now.txt').read().split())
import glob
for p in glob.glob(S+'/dtok/*.cpp'): now|=set(re.findall(r'// as \S+ ([0-9a-f]{8})',open(p).read()))
L=[l.split() for l in open(S+'/c_eh.txt')]
g=collections.defaultdict(list)
for l in L:
    a=l[0]
    if a in now: continue
    n=int(l[1]); b=o.read(int(a,16),n); k=[]
    for i in range(0,n,4):
        w=struct.unpack('>I',b[i:i+4])[0]; op=w>>26
        if w in (0x60000000,): continue
        if op==31: k.append((op,(w>>1)&1023))
        elif op in (18,): k.append((op,w&1))
        elif op==16: k.append((op,w&0xffff if w&0xffff<0x8000 else -1, (w>>16)&31))
        elif op in (58,62) and (w>>16)&31==1: continue
        else: k.append((op,))
    g[tuple(k)].append((a,n))
G=sorted(g.values(),key=lambda v:-len(v)*v[0][1])
print(len(G),sum(len(v) for v in G if len(v)>1))
open(S+'/ehgrp.txt','w').write('\n'.join(f'{len(v)} {v[0][1]} '+' '.join(x[0] for x in v) for v in G))
