from ib5 import *
x=open(S+'/hp/ib5.cpp').read()
x=x.replace('i >> 2','i / 4',3); init('00d8ff90',x)
SC='int m_8, m_12; Sh(int t) : m_8(0), m_12(t) {}'; assert SC in x
V=['int m_8, m_12; Sh(int t) { m_8 = 0; m_12 = t; }','int m_8, m_12; Sh(int t) { m_12 = t; m_8 = 0; }','unsigned long m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {}','void* m_8; int m_12; Sh(int t) : m_8(0), m_12(t) {}','int m_8, m_12; Sh(int t) : m_8(0) { m_12 = t; }','int m_8, m_12; Sh(int t) { st(t); } void st(int t) { m_12 = t; m_8 = 0; }','int m_8; int m_12; Sh(const int& t) : m_8(0), m_12(t) {}']
al=[]
BS='struct Sh : RO { '
def up(s): # split into base with two members
  return s
base=[('struct Sh : RO { '+SC,z) for z in ()]
full='struct Sh : RO { '+SC
A=['struct Sh : RO { '+v for v in V]
A+=['struct S0 : RO { int m_8, m_12; S0(int t) : m_8(0), m_12(t) {} }; struct Sh : S0 { Sh(int t) : S0(t) {}','struct S1 { int m_8, m_12; S1(int t) : m_8(0), m_12(t) {} }; struct Sh : RO, S1 { Sh(int t) : S1(t) {}','struct Sh : RO { int m_8, m_12; Sh(int t, int u = 0) : m_8(u), m_12(t) {}','struct Sh : RO { int m_8, m_12; __attribute__((always_inline)) Sh(int t) : m_8(0), m_12(t) {}']
CX='virtual void ab(const Tr& t, float tol, Aa& o) const; };\n'; assert CX in x
B=[CX,CX+'struct Cv : Sh { float m_16; Cv(int t, float r) : Sh(t), m_16(r) {} };\n',CX+'struct Cv : Sh { float m_16; Cv(int t, float r) : Sh(t) { m_16 = r; } };\n']
J=[]
for i,a in enumerate([full]+A):
  for j,c in enumerate(B):
    for no in (0,1):
      y=x.replace(full,a).replace(CX,c)
      if j: y=y.replace('struct Cx : Sh { float m_16;','struct Cx : Cv {').replace(': Sh(6), m_16(r)',': Cv(6, r)')
      if no: y=y.replace('virtual ~RO();','virtual ~RO() ;') if False else y.replace('{ m_92 = 0; m_80 = pl;',', m_92(0) { m_80 = pl;')
      J.append((y,(i,j,no)))
ev(J,out='hp/ib6',top=8); s=open(S+'/hp/ib6.cpp').read(); show(s,w=180)
