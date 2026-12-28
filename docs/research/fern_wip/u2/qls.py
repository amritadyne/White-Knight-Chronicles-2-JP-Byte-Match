import os,re,bat,struct; from common import *
S=os.environ['S']; have=set(open(S+'/m_now.txt').read().split()); F=load_functions(); o=Original()
for a in sorted(F):
    if a<0xa1ff20: continue
    h='%08x'%a; n=F[a] if isinstance(F[a],int) else F[a][0]
    if not 250<=n<=2600: continue
    w=struct.unpack('>%dI'%(n//4),o.read(a,n))
    if any(x>>26==18 and x&3==1 and ((x&0x3fffffc)-(0x4000000 if x&0x2000000 else 0))+4*i==0 for i,x in enumerate(w)):
        t=bat.target(h); print(h,n,'have' if h in have else 'OPEN',sum(x=='bl' for x in t))
