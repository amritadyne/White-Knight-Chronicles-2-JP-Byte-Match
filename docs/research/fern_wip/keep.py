import sys,struct,collections; sys.path.insert(0,'tools'); from common import *
F=load_functions(); o=Original(); m={int(l[:8],16) for l in open('/home/user/land/build/check.log') if 'MATCH' in l}
G=collections.defaultdict(list)
for a,z in sorted(F.items()):
    if z%4 or z<16 or a>=0xbd0000: continue
    w=struct.unpack(f'>{z//4}I',o.read(a,z))
    for i,x in enumerate(w[:12]):
        if x>>26==62 and x&3==0 and (x>>16&31)==1 and 3<=(x>>21&31)<=10:
            d=x&0xfffc; r=x>>21&31; fr=[(0x10000-(y&0xfffc)) for y in w[:12] if y>>16==0xf821]
            if fr and d<fr[0]:
                rd=sum((y>>16&31)==1 and (y&0xfffc) in (d,d+4) and y!=x and (y>>26 in (32,48,50,58,34,14)) for y in w)
                li=[j for j,y in enumerate(w[:16]) if y>>16==0xf801]
                G[(a>>16,r,rd>0,bool(li and i<li[0]))].append((a,z,a in m))
            break
for k,v in G.items(): print('%02x r%d read=%s beforeLR=%s'%k,len(v),sum(x[2] for x in v),' '.join('%08x:%d'%x[:2] for x in v[:6]))
