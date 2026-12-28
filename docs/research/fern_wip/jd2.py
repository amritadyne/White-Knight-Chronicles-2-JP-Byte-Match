from hv1 import *; import gmk
s=open(S+'/hp/jd1.cpp').read(); init('00e030f8',s)
i=s.index('SP::SP('); e=s.index('\n',i); print(s[i:e])
B={'0':s[i:e]}
B['1']='SP::SP(const Sh* s, const Tf& t) : Ph(s) { m_24 = &m_160; m_160.in(t.c[3], Qu(t)); }'
B['2']='SP::SP(const Sh* s, const Tf& t) : Ph(s), m_160(t) { m_24 = &m_160; }'
B['3']='SP::SP(const Sh* s, const Tf& t) : Ph(s) { const Qu q(t); m_160.in(t.c[3], q); m_24 = &m_160; }'
B['4']='SP::SP(const Sh* s, const Tf& t) : Ph(s) { Qu q(t); const hkV& p = t.c[3]; m_160.in(p, q); m_24 = &m_160; }'
B['5']='SP::SP(const Sh* s, const Tf& t) : Ph(s) { const hkV& p = t.c[3]; Qu q(t); m_160.in(p, q); m_24 = &m_160; }'
s=s.replace('void in(const hkV& p','Ms() {} Ms(const Tf& t) { in(t.c[3], Qu(t)); } void in(const hkV& p')
L={'0':'','a':'m_32 = -16;'}
X={'n':[],'pub':[('hkArray<u32> m_136, m_148;','hkArray<u32> m_136; hkArray<void*> m_148;')],'ord':[('m_32 = -16; }','m_32 = (s8)0xf0; }')],'u8':[('s8 m_32','u8 m_32'),('m_32 = -16; }','m_32 = 0xf0; }')],'bs':[('m_32 = -16; }','} void _q() {}')],'sbase':[('struct Ph : Wb {','struct W1 : Wb { W1(const Sh* s, int t) : Wb(s, t) { m_32 = -16; } virtual ~W1() {} }; struct Ph : W1 {'),(': Wb(s, 2) { m_32 = -16; }',': W1(s, 2) {}')]}
J=[]
for b,v in B.items():
  for x,l in X.items():
    u=s.replace(s[s.index('SP::SP('):s.index('\n',s.index('SP::SP('))],v)
    ok=1
    for p,q in l:
      if p not in u: ok=0
      u=u.replace(p,q)
    if ok: J.append((u,(b,x)))
ev(J,out='hp/jd2',top=6); raw(open(S+'/hp/jd2.cpp').read(),n=0,m=40)
