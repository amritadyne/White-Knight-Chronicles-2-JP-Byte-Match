import sys,struct,re; sys.path.insert(0,'tools'); from common import *
F=load_functions(); o=Original(); m={l[:8] for l in open('build/check.log') if re.search(r'\bMATCH\b',l)}
R=[]
for a,s in F.items():
    if s<400 or '%08x'%a in m: continue
    w=struct.unpack(f'>{s//4}I',o.read(a,s//4*4))
    n=0
    for i in range(len(w)-20):
        x=w[i]
        if x>>26==21 and (x&0xffff)==((31<<11)|(1<<6)|(31<<1)):   # rlwinm r,r,31,1,31
            if any((y&0xffff)==((4<<11)|(0<<6)|(27<<1)) and y>>26==21 for y in w[i:i+14]) and any(y>>26==14 and (y&0xffff)==0xfff4 for y in w[i:i+16]): n+=1
    if n: R.append((s,a,n))
R.sort(); print(len(R),sum(r[0] for r in R)); print(' '.join('%08x:%d%s'%(a,s,'' if n==1 else 'x%d'%n) for s,a,n in R))
