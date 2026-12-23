import re,struct
from common import *
o=Original();F=load_functions()
M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base7.log').read()))
u=m=0;ub=0;small=[]
for a,n in F.items():
    W=struct.unpack('>%dI'%(n//4),o.read(a,n)[:n//4*4])
    k=sum(1 for i,w in enumerate(W[:-1]) if w>>26==18 and w&1 and W[i+1]!=0x60000000 and W[i+1]!=0xe8410028)
    if not k: continue
    if a in M: m+=1
    else: u+=1;ub+=n; small.append((n,a))
print('matched',m,'unmatched',u,ub,'<=256:',sum(n<=256 for n,a in small)); print(' '.join('%08x'%a for n,a in sorted(small)[:30]))
