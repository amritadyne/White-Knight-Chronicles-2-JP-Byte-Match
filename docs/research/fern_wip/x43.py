from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00dcd02c.cpp').read()
m=re.search(r'struct In \{ const Di\* m_0;[^}]*\};',s).group(0); print(m)
PD='struct Pd { const Di* v; const Di* operator->() const { return v; } const Di& operator*() const { return *v; } operator const Di*() const { return v; } }; '
R('00dcd02c',[(m,[PD+m.replace('const Di* m_0;','Pd m_0;'),m+' struct In2 : In { };','struct In0 { const Di* m_0; }; struct In : In0 { u32 z[19]; u32 m_80; };','struct In0 { const Di* m_0; u32 z[19]; u32 m_80; const Di& gd() const { return *m_0; } const Di* gp() const { return m_0; } }; struct In : In0 {};',PD.replace('{ return v; } const Di&','{ const Di* q = v; return q; } const Di&')+m.replace('const Di* m_0;','Pd m_0;')]),
 ('struct Cd { const Sh* m_0; u32 m_4; const void* m_8; const Cd* m_12;',['struct Cd { const Sh* m_0; u32 m_4; const void* m_8; const Cd* m_12; const Sh* sh() const { return m_0; }']) if 0 else ('t = b.m_0->m_12',['t = (&b)->m_0->m_12']),
 ('const Cd& a, const Cd& b, const In& i, BC& o)',['const Cd& a, const Cd& b, const In0& i, BC& o)']),('const Cd& a, const Cd& b, const In& i, PC& o);',['const Cd& a, const Cd& b, const In0& i, PC& o);'])])
