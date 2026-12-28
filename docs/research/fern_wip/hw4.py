from hv1 import *; from cds import *
import re
b=open(S+'/hp/hw3.cpp').read(); m=re.search(r'Ib\([^)]*\) (\{[^}]*\})',b).group(1); print(m)
L=[x.strip()+';' for x in m[1:-1].split(';') if x.strip()]
random.seed(5); al=['{ %s }'%' '.join(random.sample(L,len(L))) for _ in range(2500)]
one=[]
for i in range(len(L)):
  for j in range(len(L)): M=L[:]; x=M.pop(i); M.insert(j,x); one.append('{ %s }'%' '.join(M))
s=cds('00d82aa8',b,[('o',m,one+al),('ty','s16 m_2;',['u16 m_2;','struct { char a, b; } y;'][:1]),('b','hkBool m_0, m_1;',['u8 m_0, m_1;','bool m_0, m_1;'])],secs=100)
raw(s,n=0,m=40)
