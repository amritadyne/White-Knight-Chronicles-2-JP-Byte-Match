from gg import *
x=g('00dba9b0')
x=x.replace('if (sum + in.m_32 > r.d) { @{o} @{r} } return 0;','u32 rs = 0; if (sum + in.m_32 > r.d) { @{o} @{r} } return rs;')
x=opt(x,'r',['rs = 1 + (e != 0);','rs = e != 0; rs++;','rs = e != 0 ? 2 : 1;']); x=opt(x,'et',['int'])
x=opt(x,'c1',['const hkV& ps = a.m_8->col(3); const Cv* t = b.m_0; const Cv* s = a.m_0; hkV tr[3];','const Cv* s = a.m_0; const Cv* t = b.m_0; const hkV& ps = a.m_8->col(3); hkV tr[3];','const Cv* t = b.m_0; hkV tr[3]; const Tf& ta = *a.m_8; const hkV& ps = ta.col(3); const Cv* s = a.m_0;','const Tf& ta = *a.m_8; const Cv* s = a.m_0; const Cv* t = b.m_0; hkV tr[3]; const hkV& ps = ta.col(3);'])
print(x)
x=g('00de5b18')
x=x.replace('cab(t, m_32, m_48, m_16 + f, o);','@{cl}').replace('g_01219f40;','g_01219f40; static inline V4 ab2(V4 a) { return vec_andc(a, g_01219f40); }')
x=x[:-1]+",cl=['const float r = m_16 + f; cab(t, m_32, m_48, r, o);','cab(t, m_32, m_48, f + m_16, o);','cab(t, m_32, m_48, m_16 + f, o); return;'])"
print(x)
