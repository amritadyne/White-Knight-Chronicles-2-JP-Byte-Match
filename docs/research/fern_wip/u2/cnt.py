import os
from common import *
S=os.environ['S']; have=set(open(S+'/mall.txt').read().split()); F=load_functions()
for n,lo,hi in (('libstdc++',0x101c000,0x1058000),('dlmalloc',0xb9c4f0,0xba1074),('b8b-c80',0xb8b000,0xc80000)):
    L=[(a,(v if isinstance(v,int) else v.size)) for a,v in F.items() if lo<=a<hi]; U=[(a,s) for a,s in L if '%08x'%a not in have]
    print(n,len(L),'unmatched',len(U),'bytes',sum(s for _,s in U),'sizes',sorted(s for _,s in U)[::max(1,len(U)//12)])
