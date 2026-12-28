from hv1 import *; import itertools
s=open(S+'/hp/ka2a.cpp').read(); init('00e01db4',s); i=s.index('b[15] = 0;'); e=s.index('}\n// as'); J=[]
L=[15,30,12,13,14,28,29]
for x in itertools.permutations(L):
  if x.index(15)<x.index(30) and x.index(28)<x.index(29): J.append((s[:i]+' '.join('b[%d] = 0;'%k for k in x)+' '+s[e:],x))
for z in ('b[31]','*(int*)(b+12) &= 255','m_48[3] &= 255'): J.append((s[:i]+'b[15] = 0; b[30] = 0; '+'%s;'%z+' b[28] = 0; b[29] = 0; '+s[e:],z))
ev(J,out='hp/ka4',top=3); raw(open(S+'/hp/ka4.cpp').read(),n=0,m=10)
