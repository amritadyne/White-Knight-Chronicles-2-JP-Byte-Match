from hv1 import *; import gmk,itertools
s=open(S+'/x9_00e030f8.cpp').read()
s='#include "wkc2.h"\n'+s
init('00e030f8',s)
A0='struct Ar { void* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };'
P0='struct Ph : Wb { hkArray<u32> m_136, m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };'
assert A0 in s and P0 in s
AR={'mil':'Ar() : d(0), n(0), c(0x80000000) {}','body':'Ar() { d = 0; n = 0; c = 0x80000000; }','rev':'Ar() { c = 0x80000000; n = 0; d = 0; }','cnd':'Ar() : c(0x80000000) { d = 0; n = 0; }','T':'Ar() : d((void*)0), n(0), c((int)0x80000000) {}','nd':'Ar() { n = 0; d = 0; c = 0x80000000; }','dn':'Ar() { d = 0; c = 0x80000000; n = 0; }','ch':'Ar() { d = 0; n = 0; c = 0x80000000; }','set':'Ar() { init(0, 0, 0x80000000); } void init(void* a, int b, int e) { d = a; n = b; c = e; }'}
PH={'two':'struct Ph : Wb { Ar m_136, m_148; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
'lev':'struct P0_ : Wb { Ar m_136; P0_(const Sh* s) : Wb(s, 2) {} virtual ~P0_() {} }; struct Ph : P0_ { Ar m_148; Ph(const Sh* s) : P0_(s) { m_32 = -16; } virtual ~Ph(); };',
'arr':'struct Ph : Wb { Ar m_136[2]; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
'pair':'struct Pr { Ar a, b; }; struct Ph : Wb { Pr m_136; Ph(const Sh* s) : Wb(s, 2) { m_32 = -16; } virtual ~Ph(); };',
'par':'struct Ph : Wb { Ar m_136, m_148; Ph(const Sh* s, int k = -16) : Wb(s, 2) { m_32 = k; } virtual ~Ph(); };',
'fn':'struct Ph : Wb { Ar m_136, m_148; Ph(const Sh* s) : Wb(s, 2) { st(-16); } void st(int k) { m_32 = k; } virtual ~Ph(); };',
'sub':'struct Bp { s8 t; void st(int k) { t = k; } }; struct Ph : Wb { Ar m_136, m_148; Ph(const Sh* s) : Wb(s, 2) { ((Bp*)&m_32)->st(-16); } virtual ~Ph(); };',
'one':'struct Ph : Wb { Ar m_136; Ar m_148; Ph(const Sh* s) : Wb(s, 2), m_136(), m_148() { m_32 = -16; } virtual ~Ph(); };'}
E={'0':'','m':'m_160.in(t.c[3], Qu(t)); m_24 = &m_160;'}
J=[]
for (a,x),(p,y) in itertools.product(AR.items(),PH.items()):
  u=s.replace(A0,'struct Ar { void* d; int n; int c; %s };'%x).replace(P0,y); J.append((u,(a,p)))
  J.append((u.replace('m_32 = -16; }','}').replace(': Ph(s) {',': Ph(s) { m_32 = -16;'),(a,p,'late'))); 
ev(J,out='hp/jd1',top=6); raw(open(S+'/hp/jd1.cpp').read(),n=0,m=40)
