from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00f9a4e0').read()
i=s.index('AC::AC('); print(s[i:i+400]); B=s[i:s.index('// as')]
h=re.search(r'm_12 = 1\.0f; m_8 = 0; m_56 = 1\.0f;',B).group(0)
T=['m_12 = 1.0f;','m_8 = 0;','m_56 = 1.0f;']
v=[B.replace(h,' '.join(p)) for p in itertools.permutations(T)]
v+=[B.replace(h,'').replace(': m_40(b)',x) for x in (': m_8(0), m_12(1.0f), m_40(b), m_56(1.0f)',': m_12(1.0f), m_40(b), m_56(1.0f)')]
v+=[B.replace(h,'m_12 = 1.0f; m_56 = 1.0f;').replace(': m_40(b)',': m_8(0), m_40(b)'),B.replace(h,'m_56 = 1.0f;').replace(': m_40(b)',': m_8(0), m_12(1.0f), m_40(b)'),B.replace(h,'m_12 = 1.0f; m_8 = 0;').replace(': m_40(b)',': m_40(b), m_56(1.0f)'),B.replace(h,'m_8 = 0; m_12 = 1.0f;').replace(': m_40(b)',': m_40(b), m_56(1.0f)'),B.replace(h,'m_8 = 0;').replace(': m_40(b)',': m_12(1.0f), m_40(b), m_56(1.0f)')]
R('00f9a4e0',[(B,v),('struct AC : hkReferencedObject { int m_8;',['struct AC : hkReferencedObject { u32 m_8;','enum Es { E0 }; struct AC : hkReferencedObject { Es m_8;','struct AC : hkReferencedObject { void* m_8;']),('Aq() : d(0), n(0), c(0x80000000) {}',['Aq() { d = 0; n = 0; c = 0x80000000; }','Aq() : d(0), n(0), c(int(0x80000000)) {}'])])
s=open(K%'00cdd4c4').read()
i=s.index('Rs Pr::lh('); print(s[i:i+700])
hc=re.search(r'Hd\(\) \{.*?\}',s).group(0)
a='m_0 = 0x57E0E057;';b='m_4 = 0x10C0C010;';c='m_40[0] = 0;'
R('00cdd4c4',[(hc,['Hd() { fn_00c86b30(this, -1, 64); %s }'%' '.join(p) for p in itertools.permutations([a,b,c])]+['Hd() { fn_00c86b30(this, -1, sizeof(*this)); u32* q = &m_0; q[0] = 0x57E0E057; q[1] = 0x10C0C010; m_40[0] = 0; }']),('u32 m_0, m_4, m_8;',['int m_0, m_4, m_8;','int m_[2]; u32 m_8;']),
 ('q->m_0 == h.m_0 && q->m_4 == h.m_4',['h.m_0 == q->m_0 && h.m_4 == q->m_4','((Hd*)b)->m_0 == h.m_0 && ((Hd*)b)->m_4 == h.m_4','!(q->m_0 != h.m_0 || q->m_4 != h.m_4)','q->ok(h)','ok(*q, h)']),('const char* ve() const',['bool ok(const Hd& h) const { return m_0 == h.m_0 && m_4 == h.m_4; } const char* ve() const'])])
