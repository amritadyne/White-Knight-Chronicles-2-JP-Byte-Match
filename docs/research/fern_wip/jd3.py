from hv1 import *; import gmk
s=open(S+'/hp/jd2.cpp').read(); init('00e030f8',s)
i=s.index('struct Ph : Wb'); j=s.index('virtual ~Ph(); };',i)+17
J=[]
PH=dict(
 a='struct Ph : Wb { Ar m_136, m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
 b='struct Ph : Wb { hkArray<void*> m_136; hkArray<void*> m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
 c='struct AA { u32 d; int n; int c; AA() : d(0), n(0), c(0x80000000) {} }; struct Ph : Wb { AA m_136; Ar m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
 d='struct AA { u32 d; int n; int c; AA() { c = 0x80000000; n = 0; d = 0; } }; struct Ph : Wb { AA m_136; Ar m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
 e='struct AA { u32 d; int n; int c; AA() { d = 0; n = 0; c = 0x80000000; } }; struct Ph : Wb { Ar m_136; AA m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
 f='struct A0 { u32 d; int n; int c; A0() { d = 0; n = 0; c = 0x80000000; } }; struct AA : A0 { u32 x[0]; AA() {} }; struct Ph : Wb { AA m_136; AA m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
 g='struct A0 { u32 d; int n; int c; A0() { d = 0; n = 0; c = 0x80000000; } }; struct AA : A0 { AA() {} }; struct Ph : Wb { AA m_136; A0 m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
 h='struct Ph : Wb { Ar m_136, m_148; Ph(const Sh* s); virtual ~Ph(); }; inline Ph::Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; }',
 k='struct Ph : Wb { Ar m_136, m_148; Ph(const Sh* s, int t) : Wb(s, t) { m_32 = -16; } virtual ~Ph(); };')
for k,v in PH.items():
  for r in (0,1):
    u=s[:i]+v+s[j:]
    if k=='k': u=u.replace(': Ph(s)',': Ph(s, 2)')
    if r: u=u.replace('virtual ~Ph();','virtual ~Ph() {}')
    J.append((u,(k,r)))
ev(J,out='hp/jd3',top=6)
