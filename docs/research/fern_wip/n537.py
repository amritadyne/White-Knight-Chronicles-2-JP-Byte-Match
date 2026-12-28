import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='0104f17c'; sy='_Z11fn_%sPK11Co_%sPKcS3_S3_S3_'%(a,a)
b=open(S+'/z6.cpp').read(); cur=re.search(r'#define TAIL (.*)',b).group(1); L0='return n1 < n2 ? -1 : n1 != n2;'; assert L0 in b
TT={'d':cur,'1':'{ int k = n1 - n2; return k == 0 ? 0 : n1 < n2 ? -1 : 1; }','2':'{ int k = n2 - n1; return k == 0 ? 0 : n2 > n1 ? -1 : 1; }','3':'{ int k = n1 - n2; return k == 0 ? 0 : n2 > n1 ? -1 : 1; }','4':'{ int k = n1 - n2; return k == 0 ? 0 : k < 0 ? -1 : 1; }'}
LL={'0':L0,'1':'return n2 > n1 ? -1 : n2 != n1;','2':'return n1 < n2 ? -1 : n2 != n1;','3':'return n2 > n1 ? -1 : n1 != n2;','4':'return (n1 < n2) ? -1 : ((n1 ^ n2) != 0);','5':'return n1 < n2 ? -1 : n1 == n2 ? 0 : 1;','6':'{ int k_ = n1 != n2; return n1 < n2 ? -1 : k_; }','7':'{ int k_ = n2 - n1; return n1 < n2 ? -1 : k_ != 0; }'}
DD=re.search(r'Bs<E> s1[^\n]*',b[b.index('static inline int lcoll'):]).group(0); print(DD)
DV={'0':DD,'1':'Bs<E> s1, s2; u32 n1 = l1 - f1; u32 n2 = l2 - f2;','2':'Bs<E> s1, s2; u32 n2 = l2 - f2; u32 n1 = l1 - f1;','3':'Bs<E> s1; u32 n1 = l1 - f1; Bs<E> s2; u32 n2 = l2 - f2;','4':'Bs<E> s1; u32 n2 = l2 - f2; Bs<E> s2; u32 n1 = l1 - f1;'}
J=[(b.replace(cur,t).replace(L0,l).replace(DD,d),tn+ln+dn) for (tn,t),(ln,l),(dn,d) in itertools.product(TT.items(),LL.items(),DV.items())]
r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:14]); open(S+'/z7.cpp','w').write(J[r[0][2]][0])
