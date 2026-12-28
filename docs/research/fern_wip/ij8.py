from ij1 import *; import itertools
b=open(S+'/hp/ij5.cpp').read(); init('00dc2200',b)
HD='const Msp* const s = (const Msp*)a.m_s; const int n = s->m_n; m_c.rv(n);'
HDs=[HD,'const int n = ((const Msp*)a.m_s)->m_n; m_c.rv(n); const Msp* const s = (const Msp*)a.m_s;','const Msp* const s = (const Msp*)a.m_s; const hkV* const sv = s->m_s; const int n = s->m_n; m_c.rv(n);','const Msp& q = *(const Msp*)a.m_s; const hkV* const sv = q.m_s; const Msp* const s = &q; const int n = q.m_n; m_c.rv(n);','const Msp* const s = (const Msp*)a.m_s; const int n = s->gn(); m_c.rv(n);','const Msp* const s = (const Msp*)a.gs(); const int n = s->gn(); m_c.rv(n);','const Msp* const s = (const Msp*)a.m_s; m_c.rv(s->m_n); const int n = s->m_n;','const Msp* s = static_cast<const Msp*>(a.m_s); int n; n = s->m_n; m_c.rv(n);']
AI=re.search(r'Ai\(\) \{.*?\}',b).group(0)
st=['this->d = b;','this->n = 0;','this->c = 0x80000000 | N;']
AIs=[AI]+['Ai() { %s }'%' '.join(p) for p in itertools.permutations(st)]+['Ai() : Ar<T>(b, 0, 0x80000000 | N) {}','Ai() : Ar<T>(b, 0, 0x80000000 | N) { }']
b=b.replace('  Ar() :','  Ar(T* p, int a, int e) : d(p), n(a), c(e) {} Ar() :',1).replace('int m_n; int p[3]; hkV m_s[8];','int m_n; int p[3]; hkV m_s[8]; int gn() const { return m_n; }').replace('const Mo* mo() const','const Sh* gs() const { return m_s; } const Mo* mo() const',1)
SV=[('s->m_s[i]',None),('sv[i]',1)]
CA='CA(Mg* g) : m_g(g) {}'
CAs=[CA,'CA(Mg* g) { m_g = g; }']
MC=['Ai<Kp, 4> m_c;']
J=[]
for h in HDs:
  for a_ in AIs:
    for c in CAs:
      y=b.replace(HD,h).replace(AI,a_).replace(CA,c); J.append((y,(HDs.index(h),AIs.index(a_),CAs.index(c))))
      if 'sv' in h: J.append((y.replace('s->m_s[i]','sv[i]'),(HDs.index(h),AIs.index(a_),CAs.index(c),'sv')))
R=RO0=re.search(r'RO\(\) : m_ref\(1\) \{\}',b).group(0)
J+=[(b.replace(R,'RO() { m_ref = 1; }'),'ro'),(b.replace('CA : RO {','CA_ : RO { CA_() {} virtual ~CA_() {} virtual void c0(); }; struct CA : CA_ {'),'lvl')]
ev(J,out='hp/ij8',top=8)
