import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
import itertools
S='/tmp/claude-0/s/551377546439/scratchpad'
L0='      T::mov(my() + o, my() + ro, n0);\n      T::mov(my() + o + n, my() + o + n0, m);\n      T::mov(my() + o + n0, my() + ro + n, n - n0);'
A=['my() + o','(my() + o)','s.my() + o']; 
P1=['my() + ro + n','s.my() + ro + n','cstr() + ro + n','(my() + ro) + (int)n','my() + (int)ro + n','my() + ro + (__SIZE_TYPE__)n','&my()[ro] + n','&my()[ro + n]','my() + n + ro - 0']
P2=['my() + o + n0','my() + (o + n0)','my() + n0 + o','s.my() + o + n0']
P3=['my() + o + n','my() + (o + n)','my() + n + o','s.my() + o + n']
P4=['n - n0','(u32)(n - n0)']
for a,sy in (('0102cd04','_ZN2BsItE8replacedEjjPKtj'),('0104b044','_ZN2BsIcE8replacedEjjPKcj')):
  b=open(S+'/rep_%s.cpp'%a).read(); assert L0 in b
  J=[]
  for i,(p1,p2,p3) in enumerate(itertools.product(P1,P2,P3)):
    J.append((b.replace(L0,'      T::mov(my() + o, my() + ro, n0);\n      T::mov(%s, my() + o + n0, m);\n      T::mov(%s, %s, n - n0);'%(p3,p2,p1)),'%s|%s|%s'%(p1,p2,p3)))
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:10]); open(S+'/rep2_%s.cpp'%a,'w').write(J[r[0][2]][0])
