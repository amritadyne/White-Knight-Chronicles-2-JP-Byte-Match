from lv2 import *
s=src('00de1b38'); A='struct St : Sh { Hk<float> m_96; hkBool m_108; '; assert A in s
f=lambda m,b:s.replace(A,m+b).replace(': Sh(0) { m_16 = h->m_16',': M(0) { m_16 = h->m_16')
V=[f('struct M : Sh { Hk<float> m_96; M(int) : Sh(0) {} }; ','struct St : M { hkBool m_108; '),
f('struct M : Sh { Hk<float> m_96; hkBool m_108; M(int) : Sh(0) {} }; ','struct St : M { '),
f('struct M : Sh { M(int) : Sh(0) { m_29 = 0; } }; ','struct St : M { Hk<float> m_96; hkBool m_108; ').replace('m_16 = h->m_16; m_29 = 0;','m_16 = h->m_16;'),
s.replace('Sh(int) {}','Sh(int) { m_29 = 0; }').replace('m_16 = h->m_16; m_29 = 0;','m_16 = h->m_16;'),
s.replace('Sh(int) {}','Sh(int) : m_29(0) {}').replace('m_16 = h->m_16; m_29 = 0;','m_16 = h->m_16;'),
s.replace(': Sh(0) { m_16 = h->m_16; m_29 = 0;',': Sh(0) { m_29 = 0; m_16 = h->m_16;')]
go('00de1b38',V)
s=src('00e61da4'); print(s[s.index('struct CB;'):])
