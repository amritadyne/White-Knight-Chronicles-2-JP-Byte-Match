from gg import *
s=open(S+'/m295.body').read()
i=s.index("_df="); t=s[i:].split('\n')[:2]; print('\n'.join(t))
IG=['Ls8* gt() { Ls8* l = m_220; if (!l) { void* p = Ls8::operator new(4); l = (Ls8*)p; new (p) Ls8; m_220 = (Ls8*)p; } return l; }',
'Ls8* gt() { Ls8* l = m_220; if (!l) { void* p = Ls8::operator new(4); l = (Ls8*)p; new (p) Ls8; *(void**)&m_220 = p; } return l; }',
'Ls8* gt() { Ls8* l = m_220; if (!l) { Ls8* n = new Ls8; l = n; *(u32*)&m_220 = (u32)n; } return l; }',
'Ls8* gt() { Ls8* l = m_220; if (!l) { u32 p = (u32)Ls8::operator new(4); l = (Ls8*)p; new (l) Ls8; *(u32*)&m_220 = p; } return l; }',
'Ls8* gt() { void* l = m_220; if (!l) { Ls8* n = new Ls8; l = n; m_220 = n; } return (Ls8*)l; }',
'Ls8* gt() { u32 l = (u32)m_220; if (!l) { Ls8* n = new Ls8; l = (u32)n; m_220 = n; } return (Ls8*)l; }',
'Ls8* gt() { Ls8* l; if (!m_220) { Ls8* n = new Ls8; m_220 = n; l = n; } else l = m_220; return l; }',
'A0* gt2() { Ls8* l = m_220; if (!l) { l = new Ls8; m_220 = l; } return &l->b; }',
'A0& gt3() { if (!m_220) { Ls8* l = new Ls8; m_220 = l; return l->b; } return m_220->b; }']
x=g('00df3ff4')
x=opt(x,'gt',IG); x=opt(x,'b',['A0& a = @{ac}; const int i = a.ix(p); a.d[i] = 0;'])
print(x[:-1]+",ac=['gt()->b','*gt2()','gt3()'],xx=[''])")
