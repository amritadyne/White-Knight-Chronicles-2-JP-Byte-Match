from jd6 import *; from cds import *
o=re.search(r'struct M0 \{.*\n',t).group(0); 
M=['struct M0 { u32 zz; M0() {} virtual ~M0(); virtual void m0(); }; struct Mo : M0 { u32 z[68]; void* m_280; u32 q; Mo() : m_280(0) {} virtual ~Mo() {} virtual void m0(); }; struct Mk : Mo { Mk() {} virtual ~Mk(); virtual void m0(); };\n',
'struct M0 { u32 zz; M0() {} virtual ~M0(); virtual void m0(); }; struct Mo : M0 { u32 z[68]; void* m_280; u32 q; Mo() {} virtual ~Mo() {} virtual void m0(); }; struct Mk : Mo { Mk() { m_280 = 0; } virtual ~Mk(); virtual void m0(); };\n',
'struct M0 { u32 zz; M0() {} virtual ~M0(); virtual void m0(); }; struct Mo : M0 { Mo() {} virtual ~Mo() {} virtual void m0(); }; struct Mk : Mo { u32 z[68]; void* m_280; u32 q; Mk() : m_280(0) {} virtual ~Mk(); virtual void m0(); };\n',
'struct M0 { u32 zz; M0() {} virtual ~M0(); virtual void m0(); }; struct Mo : M0 { u32 z[68]; void* m_280; u32 q; Mo() {} virtual ~Mo() {} virtual void m0(); }; struct Mk : Mo { Mk() {} virtual ~Mk(); virtual void m0(); };\n']
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
st=B0[:-1].split('; ')
import itertools,random
random.seed(3)
B=[]
for i in range(len(st)):
  for j in range(len(st)):
    if i!=j: q=st[:]; q.insert(j,q.pop(i)); B.append('; '.join(q)+';')
B=[B0]+list(dict.fromkeys(B))
s=cds('00df32f0',t,[('mot',o,M),('ord',B0,B)],secs=100,out='hp/jd7'); raw(s,n=0,m=50)
