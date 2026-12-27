from alt2 import R
import re
KD='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
rd=lambda a: open(KD%a).read()
s=rd('00dea7b8'); m=re.search(r'm_12 = d|m_12\(d\)',s)
o=re.search(r'(m_16 = 0; |m_40 = 0; |m_44 = 0; |m_48 = 0; ){4}|m_20 = a; m_24 = b; m_16 = 0; m_40 = 0; m_44 = 0; m_48 = 0;|m_16 = 0; m_20 = a; m_24 = b; m_40 = 0; m_44 = 0; m_48 = 0;',s).group(0); print(o)
Z=['m_20 = a; m_24 = b; m_40 = 0; m_44 = 0; m_48 = 0; m_16 = 0;','m_20 = a; m_24 = b; m_44 = 0; m_48 = 0; m_16 = 0; m_40 = 0;','m_20 = a; m_24 = b; m_48 = 0; m_16 = 0; m_40 = 0; m_44 = 0;','m_20 = a; m_24 = b; m_16 = 0; m_48 = 0; m_44 = 0; m_40 = 0;','m_16 = 0; m_40 = 0; m_44 = 0; m_20 = a; m_24 = b; m_48 = 0;','m_20 = a; m_24 = b; m_16 = 0; m_48 = 0; m_40 = 0; m_44 = 0;']
R('00dea7b8',[('const u8 p = m_28; Da* d0 = m_12;',['Da* d0 = m_12; const u8 p = m_28;']),(o,Z)])
s=rd('00f5b724'); w=re.search(r'WC\(\)[^{]*\{[^}]*\}',s).group(0); r=re.search(r'RC\(\) : m_16\(0\) \{[^}]*\}',s).group(0); print(w,r)
R('00f5b724',[(w,['WC() {}','WC() : m_12(0) {}']),(r,['RC() : m_16(0) { m_12 = 0; m_8 = 0; m_9 = 1; }','RC() : m_16(0) { m_8 = 0; m_9 = 1; }','RC() { m_16 = 0; m_12 = 0; m_8 = 0; m_9 = 1; }']),('RC* n = new RC;',['u32* q = &b.m_16; RC* n = new RC;']),('n->m_20.m_12 = &b.m_16;',['{ u32* q2 = &b.m_16; n->m_20.m_12 = q2; }'])])
