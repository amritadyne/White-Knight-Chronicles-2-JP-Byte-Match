import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
import itertools
S='/tmp/claude-0/s/551377546439/scratchpad'
L1='T::mov(my() + o, my() + (ro + n - n0), n);'; L2='T::mov(my() + o + n0, my() + ro + n, n - n0);'; G='  Bs& replace(u32 o, u32 n0, const Bs& s, u32 ro, u32 n) {'
V1={'0':L1,'a':'T::mov(my() + o, my() + (n + ro - n0), n);','b':'T::mov(my() + o, my() + ro + n - n0, n);','c':'T::mov(my() + o, my() + (ro + (n - n0)), n);','d':'T::mov(my() + o, my() + (n - n0 + ro), n);'}
V2={'0':L2,'a':'T::mov(my() + o + n0, my() + n + ro, n - n0);','b':'T::mov(my() + o + n0, my() + (ro + n), n - n0);','c':'T::mov(my() + o + n0, my() + (n + ro), n - n0);','d':'T::mov(my() + o + n0, n + (my() + ro), n - n0);','e':'const E* q_ = my() + ro; T::mov(my() + o + n0, q_ + n, n - n0);','f':'T::mov(my() + o + n0, &(my() + ro)[n], n - n0);'}
for a,sy in (('0102cd04','_ZN2BsItE8replacedEjjPKtj'),('0104b044','_ZN2BsIcE8replacedEjjPKcj')):
  b=open(S+'/rep_%s.cpp'%a).read(); assert L1 in b and L2 in b and G in b
  J=[(b.replace(L1,x).replace(L2,y).replace(G,g),vn+wn+gn) for (vn,x),(wn,y),(gn,g) in itertools.product(V1.items(),V2.items(),{'0':G,'c':G.replace('u32 ro, u32 n)','const u32 ro, u32 n)')}.items())]
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:10]); open(S+'/rep2_%s.cpp'%a,'w').write(J[r[0][2]][0])
