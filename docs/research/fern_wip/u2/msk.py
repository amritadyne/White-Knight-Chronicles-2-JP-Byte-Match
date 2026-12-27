import struct,sys,os,glob
from common import *
S=os.environ['S']; o=Original(); have=set(open(S+'/mall.txt').read().split())|{g[-12:-4] for g in glob.glob(S+'/gm/*.cpp')}
best={l.split()[0]:l.split()[1] for l in open(S+'/best.txt') if len(l.split())>1}
F=load_functions()
for a,v in (F.items() if isinstance(F,dict) else F):
    s=v if isinstance(v,int) else getattr(v,'size',v)
    h='%08x'%a
    if not (0xa1ff20<=a<0x101c000) or h in have or s>1000: continue
    w=struct.unpack('>%dI'%(s//4),o.read(a,s)); n=[]
    for i,x in enumerate(w):
        if x>>26==30 and (x>>2)&7==0:
            mb=((x>>6)&31)|((x>>5)&1)<<5; sh=((x>>11)&31)|((x>>1)&1)<<5
            if sh==0 and mb not in(32,48,56) and (x>>16)&31==3: n.append(mb)
    if n: print(h,s,best.get(h,'-'),n[:6])
