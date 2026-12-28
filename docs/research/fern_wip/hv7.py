from hv3b import *
b=open(S+'/hp/v_00de1b38.cpp').read()
init('00de1b38',b); E='m_96[z * m_16 + x]'; H1='SF(const Hf* p);'
F={'0':E,'1':'m_96[x + z * m_16]','2':'m_96.d[x + m_16 * z]','3':'*(m_96.d + x + z * m_16)','5':'at(x, z)','6':'at2(x, z)','7':'at3(x, z)','8':'(&m_96[x])[z * m_16]','9':'(&m_96[z * m_16])[x]','a':'m_96[(u32)x + z * m_16]','b':'m_96[ix(x, z)]','c':'m_96[ix2(x, z)]','d':'at4(z, x)','e':'at5(x, z)'}
fn='float& at(int x, int z) { return m_96[x + z * m_16]; } float& at2(int x, int z) { return m_96[z * m_16 + x]; } float& at3(int x, int z) { const int i = x + z * m_16; return m_96[i]; } int ix(int x, int z) const { return x + z * m_16; } int ix2(int x, int z) const { return z * m_16 + x; } float& at4(int z, int x) { return m_96[z * m_16 + x]; } float& at5(const int& x, const int& z) { return m_96[x + z * m_16]; } '
LP='for (int z = 0; z < m_20; z++) for (int x = 0; x < m_16; x++) '
LS={'0':LP,'1':'int x; int z; for (z = 0; z < m_20; z++) for (x = 0; x < m_16; x++) ','2':'int z; int x; for (z = 0; z < m_20; z++) for (x = 0; x < m_16; x++) ','3':'for (int z = 0; z < m_20; ++z) { for (int x = 0; x < m_16; ++x) ','4':'int x = 0; int z = 0; for (z = 0; z < m_20; z++) for (x = 0; x < m_16; x++) '}
import re
for l,ls in LS.items():
  for k,e in F.items():
    s=b.replace(H1,fn+H1).replace(E,e).replace(LP,ls)
    if l=='3': s=s.replace('p->h(x, z); }','p->h(x, z); } }')
    for w in ('p->h(x, z)','V'):
      s2=s
      if w=='V': s2=re.sub(r'%s = p->h\(x, z\);'%re.escape(e),'{ const float v = p->h(x, z); %s = v; }'%e,s)
      try: o=O_(s2)
      except Exception as ex: print(l,k,'err'); continue
      j=[i for i,x in enumerate(o) if x.startswith('mullw')]; print(l,k,w[0],cnt(T_(),o),'|'.join(o[j[-1]:j[-1]+2]),end=' ; ')
  print()
