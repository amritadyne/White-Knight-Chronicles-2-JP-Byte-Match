from gg import *
s=open(S+'/m294.body').read()
i=s.index("_df="); t=s[i:].split('\n')[:2]; print('\n'.join(t))
IG=['Ls8* gt() { if (!m_220) m_220 = new Ls8; return m_220; }','Ls8*& gt() { if (!m_220) m_220 = new Ls8; return m_220; }','Ls8* gt() { Ls8*& r = m_220; if (!r) r = new Ls8; return r; }','void ax() { m_220 = new Ls8; } Ls8* gt() { if (!m_220) ax(); return m_220; }','Ls8* gt() { if (!m_220) { Ls8** p = &m_220; *p = new Ls8; } return m_220; }','Ls8* gt() { if (!m_220) { Ls8* q = (Ls8*)Ls8::operator new(4); new (q) Ls8; m_220 = q; } return m_220; }','Ls8* gt() { if (!m_220) { m_220 = (Ls8*)Ls8::operator new(4); new (m_220) Ls8; } return m_220; }','Ls8* gt() { if (!*(u32*)&m_220) m_220 = new Ls8; return m_220; }','Ls8* gt() { if (!*(u32*)&m_220) *(u32*)&m_220 = (u32)new Ls8; return m_220; }','Ls8* gt() { return m_220 ? m_220 : (m_220 = new Ls8); }']
x=g('00df3ff4'); x=x.replace('struct EL; struct EN {','struct EL; struct EN {').replace('_en.replace(','_en.replace("Ls8* gt() { if (!m_220) m_220 = new Ls8; return m_220; }","@{gt}").replace("static void* operator new(unsigned int)","static void* operator new(unsigned int, void* p) { return p; } static void* operator new(unsigned int)").replace(',1)
x=opt(x,'al',['return tls_m->al(1, 4);']); x=opt(x,'ct',['A0() : d(0), n(0), c(0x8000) {}']); x=re.sub(r",ig=\[.*?\](?=,)","",x)
print(x[:-1]+",gt=%r)"%IG)
