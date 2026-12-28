from lv2 import *
s=src('00de1b38'); H='struct Hs : Sp { Hs() : Sp(13) {} virtual void a4(); }; '; assert H in s
R0='struct R0 { virtual void a0(); virtual void a1(); virtual void a2(); u16 m_4; u16 m_6; R0() : m_6(1) {} };'; assert R0 in s
x=s.replace(H,'').replace('struct Sh : Hs {','struct Sh : Sp { virtual void a4(); ').replace('Sh(int) {}','Sh(int) : Sp(13) {}')
r2='struct RB { virtual void a0(); virtual void a1(); virtual void a2(); }; struct R0 : RB { u16 m_4; u16 m_6; R0() : m_6(1) {} };'
r3='struct RB { virtual void a0(); }; struct R0 : RB { virtual void a1(); virtual void a2(); u16 m_4; u16 m_6; R0() : m_6(1) {} };'
V=[x,x.replace(R0,r2),x.replace(R0,r3),s.replace(R0,r2),s.replace(R0,r3)]
A='struct St : Sh { Hk<float> m_96; hkBool m_108; '
for y in list(V[:2]):
    V.append(y.replace(A,'struct M : Sh { Hk<float> m_96; M(int) : Sh(0) {} }; struct St : M { hkBool m_108; ').replace(': Sh(0) { m_16 = h->m_16',': M(0) { m_16 = h->m_16'))
go('00de1b38',V)
s=src('00e61da4'); i=s.index('struct GD_L0'); j=s.index('struct GD : GD_L0'); h='hkFinishLoadedObjectFlag f'
b=s[:i]+s[j:].replace('GD_L0','CB')
V=[b,b.replace('struct CB : hkReferencedObject { u32 m_8; CB(%s) : hkReferencedObject(f) {} virtual void c0(); }; struct GD : CB {'%h,'struct GD : hkReferencedObject { u32 m_8;').replace(': CB(f)',': hkReferencedObject(f)')]
for n in (2,3):
    V.append(b.replace('struct GD : CB',''.join('struct L%d : %s { L%d(%s) : %s(f) {} };'%(k,'CB' if k==0 else 'L%d'%(k-1),k,h,'CB' if k==0 else 'L%d'%(k-1)) for k in range(n))+'struct GD : L%d'%(n-1)).replace(') : CB(f), m_12',') : L%d(f), m_12'%(n-1)))
go('00e61da4',V)
