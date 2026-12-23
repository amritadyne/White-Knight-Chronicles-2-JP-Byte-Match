import sys,struct,re;sys.path.insert(0,'tools');from common import *
o=Original();F=load_functions()
M=set(int(m.group(1),16) for m in re.finditer(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base6.log').read()))
rows=[]
for a,n in F.items():
    if n>200000: continue
    b=o.read(a,n); W=struct.unpack('>%dI'%(n//4),b[:n//4*4])
    st=[i for i,w in enumerate(W) if w>>26==31 and (w>>1)&0x3ff==199]
    if not st: continue
    # lfsx with same RA/RB later
    k=0
    for i in st:
        ab=(W[i]>>11)&0x3ff
        if any(w>>26==31 and (w>>1)&0x3ff==535 and (w>>11)&0x3ff==ab for w in W[i+1:i+14]): k+=1
    rows.append((a,n,len(st),k,a in M))
print(len(rows),'with stvewx',sum(r[4] for r in rows),'matched'); q=[r for r in rows if r[3] and not r[4]]
print(len(q),'unmatched with pair',sum(r[1] for r in q)); q.sort(key=lambda r:r[1]); print([('%08x'%r[0],r[1],r[2],r[3]) for r in q[:40]])
