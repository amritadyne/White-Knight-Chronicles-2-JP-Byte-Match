from jd6 import *
t=open(S+'/hp/jdL1.cpp').read(); init('00df32f0',t); raw(t,n=0,m=20); print(re.search(r'En::En.*',t).group(0))
x="m_208 = (u8)(u32)s"; assert x in t
J=[]
u=t.replace('struct Sh;','struct Sh { u32 v0; u32 z1; u32 m_8; u8 m_12, m_13; u16 m_14; float m_16; int m_20; u32 m_24, m_28; };',1).replace('En(const Sh* s);','En(const Sh* s); static u32 ni(u32 x) { return x; }')
for f in ('m_208','m_164','m_205','m_156','m_160','m_200','m_528'):
  for v in ('(u8)(u32)s','(u16)(u32)s','(s8)(u32)s','(short)(u32)s','(u32)s & 1','(u32)s != 0','s ? 1 : 0','(u32)s + 1','(u32)s >> 1','(u32)s << 1','-(u32)s','~(u32)s','s->m_8','s->m_12','s->m_14','s->m_20','m_16->m_8','s == 0','!s','(u32)s | 1','(u32)(u64)(u32)s','(u32)&s->m_16','(u32)this + 16','m_32','m_33','m_16 ? 1 : 0','m_24','(u32)m_28'):
    J.append((u.replace(x,'%s = (__typeof__(%s))(%s)'%(f,f,v)),(f,v)))
u=u
J=[(a.replace('s8 m_32; u8 z[103];','s8 m_32; u8 m_33; u8 z[102];').replace('u32 b; s8 m_32;','u32 m_28; s8 m_32;'),b) for a,b in J]
R=ev(J,out='hp/jdm',top=7); raw(open(S+'/hp/jdm.cpp').read(),n=0,m=40)
print(sorted([(r[1],r[0],r[2]) for r in R])[:8])
