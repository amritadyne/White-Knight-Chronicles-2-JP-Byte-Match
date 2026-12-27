from alt2 import R
import re,os
S=os.environ['S']; t=open(S+'/keep/hj_00dbd188.cpp').read()
ff=re.search(r'm_12\.z\[3\] = 0xbf800000; m_12\.z\[8\] = 0xbf800000;',t).group(0)
R('00dbd188',[(ff,['m_12.a = -1.0f; m_12.b = -1.0f;']),('struct Ca { u32 z[14];',['struct Ca { u32 z[3]; float a; u32 z1[4]; float b; u32 z2[5];']),
('{ Tf r(*a.m_8, *b.m_8); m_12.in(a.m_0, b.m_0, r); }',['const Sh* s = a.m_0; const Sh* q = b.m_0; Tf r(*a.m_8, *b.m_8); m_12.in(s, q, r);','m_12.in(a.m_0, b.m_0, Tf(*a.m_8, *b.m_8));','ini(a, b, a.m_0, b.m_0);']),
('GL(const Cd& a',['void ini(const Cd& a, const Cd& b, const Sh* s, const Sh* q) { Tf r(*a.m_8, *b.m_8); m_12.in(s, q, r); } GL(const Cd& a'])],show=1300)
