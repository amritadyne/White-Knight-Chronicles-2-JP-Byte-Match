import os,sys,re,itertools
S=os.environ['S']; import bat
O=[];N=[]
o1='m_8 = 1; m_12 = 1; m_16 = 1; m_20 = 0; m_24 = 0; m_28 = 0; m_32 = 0; m_36 = 6; m_40 = 2; m_44 = -1.5f; m_48 = 0;'
Ps={'loop':'struct Pr { u32 a[2]; Pr() { for (int i = 0; i < 2; i++) a[i] = 0; } };','loopu':'struct Pr { u32 a[2]; Pr() { for (u32 i = 0; i < 2; i++) a[i] = 0; } };','arg':'struct Pr { u32 a, b; Pr() { s(0, 0); } void s(u32 x, u32 y) { a = x; b = y; } };','u64':'struct Pr { u32 a, b; Pr() { u64 z = 0; a = z; b = z; } };','two':'struct Q1 { u32 a; Q1() { a = 0; } }; struct Pr { Q1 a, b; };','arr':'struct Q1 { u32 a; Q1() { a = 0; } }; struct Pr { Q1 a[2]; };','arr3':'struct Q1 { u32 a; Q1() : a(0) {} }; struct Pr { Q1 a[2]; Pr() {} };','cp':'struct Pr { u32 a, b; Pr() { Pr2 z = {0, 0}; *(Pr2*)this = z; } };'}
for n,P in Ps.items():
 if n=='cp': P='struct Pr2 { u32 a, b; }; '+P
 for od in (o1,o1.replace(' m_48 = 0;',''),'m_48 = 0; '+o1.replace(' m_48 = 0;','')):
  for ini in ('',': m_8(1), m_12(1), m_16(1), m_20(0), m_24(0), m_28(0), m_32(0), m_36(6), m_40(2), m_44(-1.5f), m_48(0)'):
   for q3 in (0,1):
    if ini and od!=o1: continue
    b=(ini+' { }') if ini else '{ %s }'%od
    pp='Pr m_52;'
    O.append('#include "wkc2.h"\nstruct RB { virtual void k(); int m_4; RB(); };\n%s\nstruct Ob : RB { virtual void k(); Ob() {} };\nstruct Tx : Ob { int m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40; float m_44; %s m_48; %s virtual void k(); Tx(); };\nTx::Tx() %s\n// as ._ZN2TxC1Ev 00b0c440\n'%(P,'char*' if q3 else 'u32',pp,b)); N.append(n)
r,D=bat.score('00b0c440',O,fl=['-O2'])
print(sorted(zip(r,N))[:12])
k=r.index(min(r)); bat.show('00b0c440',D[k],900); open(S+'/keep/hx_00b0c440.cpp','w').write(O[k]); print(O[k])
