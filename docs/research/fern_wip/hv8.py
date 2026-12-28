from hv3b import *
import random,time
b=open(S+'/hp/v_00de1b38.cpp').read(); init('00de1b38',b)
C='Hf(const Hf* p) : Sh(13) { m_29 = false; }'; D='m_16 = p->m_16; m_20 = p->m_20; m_108'; import re
ad=re.search(r'Ar\(\) (\{[^}]*\}|: d[^{]*\{\})',b).group(0)
st=['m_16 = p->m_16;','m_20 = p->m_20;','m_29 = false;']
J=[]
vs=[('','virtual ~RO() {}'),('x','virtual ~RO();')]
for m,ar in perms():
 for pm in itertools.permutations(st):
  for k in range(4):
   for h in range(5):
    a,bb=' '.join(pm[:k]),' '.join(pm[k:])
    s=rp((ad,ar[1]),(C,'Hf(const Hf* p) : Sh(13) { %s }'%a),(D,bb+' m_108'))(b)
    if h==1: s=s.replace('struct Hf : Sh {','struct Hf : Sh { Hf(int) : Sh(13) { m_29 = false; }')
    if h==2: s=s.replace('hkBool m_28, m_29;','char m_28, m_29;')
    if h==3: s=s.replace('SF(const Hf* p);','SF(const Hf* p); void in(const Hf* p) { %s }'%bb).replace('{ '+bb+' m_108','{ in(p); m_108')
    if h==4: s=s.replace('Ar<float> m_96; hkBool m_108;','struct Aq : Ar<float> { Aq() {} } m_96; hkBool m_108;')
    J.append((s,m+'%d%d '%(k,h)+''.join(x[2:4] for x in pm)))
J=list({s:(s,n) for s,n in J}.values()); print(len(J))
random.seed(3); random.shuffle(J); ev(J[:700],out='hp/v8',top=8)
