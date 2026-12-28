from hv1 import *; from cds import *
OPA='''Ar& operator=(const Ar& o) { if (cap() < o.n) { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); d = (T*)TM->al(o.n * sizeof(T), 24); c = o.n | (c & 0x40000000); } n = o.n; cpy(d, o.d, n); return *this; }'''
t=H(cls=49).replace('int cap() const','static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }\n  '+OPA+'\n  int cap() const')+'''
struct Pt { u32 a, b; u64 c; }; struct Sk; struct Tr { hkV a[4]; };
struct Cb { const Sk* m_0; char p[24]; u32 m_28; };
struct Ph : RO { u32 m_8, m_12; Cb m_16; char p48[72]; Ar<Pt> m_120; int m_132; Ar<RO*> m_136, m_148; Tr m_160; Ph(const Sk* s, const Tr& t) __asm__("fn_00e03348"); virtual ~Ph() {} };
struct Sp : Ph { char p224[112]; Ar<u32> m_336; hkBool m_348; Sp(const Sk* s, const Tr& t, u32 f) : Ph(s, t), m_348(false) { m_16.m_28 = f; } virtual ~Sp(); Ph* cl() const; };
Ph* Sp::cl() const { Sp* p = new Sp(m_16.m_0, m_160, m_16.m_28); p->m_136 = m_136; p->m_148 = m_148; p->m_120 = m_120; return p; }
// as ._ZNK2Sp2clEv 00e04148
'''
if __name__=='__main__': go('00e04148',t,perms(),m=60)
