from alt2 import R
import re
KD='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
rd=lambda a: open(KD%a).read()
s=rd('00dea7b8'); m=re.search(r'm_16 = 0; m_40 = 0; m_44 = 0; m_48 = 0; m_20 = a; m_24 = b;|m_20 = a; m_24 = b; m_16 = 0; m_40 = 0; m_44 = 0; m_48 = 0;|m_20 = a; m_24 = b;',s).group(0); print(m)
R('00dea7b8',[('if (d == 0) return 0;',['if (d == 0) { d = m_12; d->ar(); }','if (!d) { m_12->ar(); d = m_12; }']),(m,['m_20 = a; m_24 = b; m_16 = 0; m_40 = 0; m_44 = 0; m_48 = 0;','m_16 = 0; m_20 = a; m_24 = b; m_40 = 0; m_44 = 0; m_48 = 0;','m_20 = a; m_24 = b; m_48 = 0; m_44 = 0; m_40 = 0; m_16 = 0;','m_48 = 0; m_44 = 0; m_40 = 0; m_16 = 0; m_20 = a; m_24 = b;'])])
s=rd('00f5b724'); w=re.search(r'WC\(\)[^{]*\{[^}]*\}',s).group(0); r=re.search(r'RC\(\) : m_16\(0\) \{[^}]*\}',s).group(0); print(w,r)
R('00f5b724',[(w,['WC() {}','WC() : m_12(0) {}']),(r,['RC() : m_16(0) { m_12 = 0; m_8 = 0; m_9 = 1; }','RC() : m_16(0) { m_8 = 0; m_9 = 1; }','RC() { m_16 = 0; m_12 = 0; m_8 = 0; m_9 = 1; }']),('RC* n = new RC;',['RC* n = new RC(); ','u32* q = &b.m_16; RC* n = new RC;'])])
s=rd('00e3fc20')
R('00e3fc20',[('~Iq() { if (this->c >= 0) TM->deallocateChunk(this->d, this->c * sizeof(T), 24); }',['~Iq() { }','~Iq() { Aq<T>* q = this; if (q->c >= 0) TM->deallocateChunk(q->d, q->c * sizeof(T), 24); }']),
 ('struct Aq { T* d; int n; int c;',['struct Aq { T* d; int n; int c; Aq() {} ~Aq() { if (c >= 0) TM->deallocateChunk(d, c * sizeof(T), 24); }','struct Aq { T* d; int n; int c; Aq() {} ~Aq() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); }','struct Aq { T* d; int n; int c; Aq() {} Aq(T* p, int q, int r) : d(p), n(q), c(r) {}'])])
