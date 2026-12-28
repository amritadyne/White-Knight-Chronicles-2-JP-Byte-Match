from qs3 import *
d='struct C { u32 z[5]; u32 m_20; };\ntypedef C* D;\nstruct O { inline hkBool operator()(const D& a, const D& b) { return a->m_20 < b->m_20; } };\n'
sweep('00e045b8',[(d,BD+Q)],0,700,1,2500)
