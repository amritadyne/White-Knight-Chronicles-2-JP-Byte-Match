import sys,struct
sys.path.insert(0,'tools')
from common import *
F=load_functions(); m={int(l,16) for l in open('build/heron/b').read().split()}
o=Original()
def fn(a): 
    s=F[a]; return struct.unpack('>%dI'%(s//4),o.read(a,s))
r=[];u=[]
for a,s in F.items():
    if a>0xc80000: continue
    w=fn(a); src={}
    for i,x in enumerate(w):
        op=x>>26
        if op in (32,34): src[(x>>21)&31]=i
        elif op==30 and (x>>2)&7==0:
            rs=(x>>21)&31; ra=(x>>16)&31; mb=((x>>6)&31)|(x&0x20); sh=((x>>11)&31)|((x&2)<<4)
            if mb==63 and sh>=32 and rs in src and i-src[rs]<6:
                if any((y&0xfc600000)==0x2c000000 and (y>>16)&31==ra and y&0xffff==0 for y in w[i+1:i+6]):
                    (r if a in m else u).append((s,a)); break
r=sorted(r);u=sorted(u);print(len(r),' '.join('%08x:%d'%(a,s) for s,a in r[:40]));print(len(u),' '.join('%08x:%d'%(a,s) for s,a in u[:60]))
