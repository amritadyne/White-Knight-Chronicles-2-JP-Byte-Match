from hv1 import *; from cds import cds; import itertools
t=open(S+'/hp/kg2a.cpp').read(); init('00d8e31c',t); i=t.index('struct R0 {'); e=t.index('static inline void st('); k=t.index('R3::R3('); q=t.index(' {',k); J=[]
H0=['struct R0 { virtual ~R0(); u16 a, m_6; R0() : m_6(1) {} }; ','struct Rb { }; struct R0 : Rb { virtual ~R0(); u16 a, m_6; R0() : m_6(1) {} }; ']
H1=['struct R1 : R0 { int m_8, m_12; R1(int t) : m_8(0), m_12(t) {} virtual ~R1(); }; struct R2 : R1 { float m_16; R2(int t, float r) : R1(t), m_16(r) {} virtual ~R2(); };',
'struct En { int v; En(int x) : v(x) {} }; struct R1 : R0 { int m_8; En m_12; R1(int t) : m_8(0), m_12(t) {} virtual ~R1(); }; struct R2 : R1 { float m_16; R2(int t, float r) : R1(t), m_16(r) {} virtual ~R2(); };',
'struct En { int v; En(int x) : v(x) {} }; struct R1 : R0 { int m_8; En m_12; R1(En t) : m_8(0), m_12(t) {} virtual ~R1(); }; struct R2 : R1 { float m_16; R2(En t, float r) : R1(t), m_16(r) {} virtual ~R2(); };',
'struct En { int v; En(int x) : v(x) {} operator int() const { return v; } }; struct R1 : R0 { int m_8; int m_12; R1(En t) : m_8(0), m_12(t) {} virtual ~R1(); }; struct R2 : R1 { float m_16; R2(En t, float r) : R1(t), m_16(r) {} virtual ~R2(); };',
'enum Et { EA, EB = 6 }; template <class E, class S_> struct En { S_ v; En(E x) : v((S_)x) {} operator E() const { return (E)v; } }; struct R1 : R0 { int m_8; En<Et,int> m_12; R1(Et t) : m_8(0), m_12(t) {} virtual ~R1(); }; struct R2 : R1 { float m_16; R2(Et t, float r) : R1(t), m_16(r) {} virtual ~R2(); };']
H3=['struct R3 : R2 { hkV m_32, m_48; As<char> m_64; int m_76; As<char> m_80; int m_92; ','struct R3 : R2 { Aa m_32_; As<char> m_64; int m_76; As<char> m_80; int m_92; \n#define m_32 m_32_.mn\n#define m_48 m_32_.mx\n']
R='R3(char* v, int n, char* p, int np, const Aa& a, float r); virtual ~R3(); };\n'
ini=t[k:q]; body=t[q:]
Is=[ini,ini.replace('(n + 3 & ~3) / 4, (n + 3 & ~3) / 4','nv(n), nv(n)'),ini.replace('R2(6, r)','R2(EB, r)')]
Bs=[body,body.replace('{ ','{ hkV hh; hh.q = sp(0.5f); ',1).replace('ml2(m_32, 0.5f)','m_32.q = vec_madd(m_32.q, hh.q, ZERO())'),' { m_32.q = a.mx.q; st(m_32, m_32, a.mn); ml2(m_32, 0.5f); m_48 = a.mn; ad(m_48, m_48, a.mx); ml2(m_48, 0.5f); }\n// as ._ZN2R3C1EPciS0_iRK2Aaf 00d8e31c\n',
' { hkV* const h = &m_32; st(*h, a.mx, a.mn); ml2(*h, 0.5f); hkV* const c = &m_48; ad(*c, a.mn, a.mx); ml2(*c, 0.5f); }\n// as ._ZN2R3C1EPciS0_iRK2Aaf 00d8e31c\n']
for (a,h),(b,g),(c,z),(d,I),(f,B) in itertools.product(enumerate(H0),enumerate(H1),enumerate(H3),enumerate(Is),enumerate(Bs)):
  if (b==4)!=(d==2): continue
  J.append((t[:i]+'static inline int nv(int n) { return (n + 3 & ~3) / 4; }\n'+h+g+'\n'+z+R+t[e:k]+I+B,(a,b,c,d,f)))
print(len(J)); ev(J,out='hp/kg4',top=8)
