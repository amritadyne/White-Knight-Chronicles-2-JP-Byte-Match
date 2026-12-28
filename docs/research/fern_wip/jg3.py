from hv1 import *; import gmk,itertools
s=open(S+'/hp/jg1.cpp').read(); init('00f6c15c',s)
i=s.index('RU::RU(const Cn& c) {'); e=s.index('}',i)+1
base=['m_16 = *(const Bl*)&c;','m_144 = 0;','m_148 = 0;','m_160 = c.m_48;','m_176 = 0;','m_180 = false;','m_192.z();','m_208.z();','m_224.z();']
D=['*(u16*)&m_180 = 0;','*(u16*)&m_176 = 0;','*(u8*)&m_176 = 0;','*(u8*)&m_144 = 0;','*(u8*)&m_148 = 0;','*(u32*)&m_180 = 0;','m_180 = true;','m_180 = false;','m_144 = 0;','m_148 = 0;','m_176 = 0;','m_180.m_bool = 2;','m_16.b[0] = 0;','m_16.b[116] = 0;','m_176 = this;','m_176 = (void*)&c;','m_176 = (void*)1;','m_144 = (void*)&c;','m_148 = (void*)&c;']
J=[]
for d in D:
  for p in range(10):
    q=base[:]; q.insert(p,d); J.append((s[:i]+'RU::RU(const Cn& c) { '+' '.join(q)+' }'+s[e:],(d,p)))
R=ev(J,out='hp/jg3',top=5); raw(open(S+'/hp/jg3.cpp').read(),n=1,m=50)
