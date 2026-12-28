from hv3b import *
import hv1
b=rp((' m_80 = p->m_80; m_24 = p->m_24;',' m_24 = p->m_24; m_80 = p->m_80;'))(t2b)
C0='Hf(const Hf* p) : Sh(13) { }'; D0='{ m_16 = p->m_16; m_20 = p->m_20; m_29 = false; m_108'
st=['m_16 = p->m_16;','m_20 = p->m_20;','m_29 = false;']
V=[]
for nm,ar in perms():
  for k in range(4):
    for pm in itertools.permutations(st):
      V.append((nm+'_%d'%k+''.join(x[2:4] for x in pm),ar,(C0,'Hf(const Hf* p) : Sh(13) { %s }'%' '.join(pm[:k])),(D0,'{ %s m_108'%' '.join(pm[k:]))))
  V.append((nm+'_i',ar,(C0,'Hf(const Hf* p) : Sh(13), m_16(p->m_16), m_20(p->m_20) { }'),(D0,'{ m_29 = false; m_108')))
  V.append((nm+'_i2',ar,(C0,'Hf(const Hf* p) : Sh(13), m_16(p->m_16), m_20(p->m_20) { m_29 = false; }'),(D0,'{ m_108')))
go('00de1b38',b,V,m=60)
