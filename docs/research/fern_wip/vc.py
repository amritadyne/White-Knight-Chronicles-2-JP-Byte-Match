import sys,struct,re;sys.path.insert(0,'tools');from common import *
from collections import Counter
o=Original();F=load_functions()
M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base7.log').read()))
N=Counter();B=Counter();small=[]
for a,n in F.items():
    if a in M: continue
    W=struct.unpack('>%dI'%(n//4),o.read(a,n)[:n//4*4]); k=set()
    op4=[w for w in W if w>>26==4]
    if not op4: continue
    k.add('any op4')
    x11={w&0x7ff for w in op4}; x6={w&0x3f for w in op4}
    if 330 in x11: k.add('vrsqrte')
    if 266 in x11: k.add('vre')
    if x6&{46}: k.add('vmadd')
    if 44 in x6: k.add('vsldoi')
    if 43 in x6: k.add('vperm')
    if 42 in x6: k.add('vsel')
    if any(w>>26==31 and (w>>1)&0x3ff==199 for w in W): k.add('stvewx')
    if not(x11-{1220}) and x6=={4}: k.add('only vxor')
    for q in k: N[q]+=1;B[q]+=n
    if 'vmadd' in k: small.append(n)
for q,n in N.most_common(): print(q,n,B[q])
small.sort(); print([sum(1 for s in small if s<=x) for x in (64,128,256,512,1024,2048,1e9)], len(M))
