import os,sys,re
S=os.environ['S']; import bat
O=[]
B='struct RB { virtual void k(); RB(); };\n'
IN='struct Ob : RB { int m_8, m_12, m_16, m_20, m_24, m_28, m_32, m_36, m_40; float m_44; PP m_48; MM virtual void k(); Ob() ININ };\n'
for rb in ('struct RB { virtual void k(); int m_4; RB(); };\n',):
 for P in ('struct Pr { char* a; char* b; Pr() : a(0), b(0) {} };','struct Pr { char* a; char* b; Pr() { a = 0; b = 0; } };','struct Pr { u32 a, b; Pr() { a = 0; b = 0; } };'):
  for il in (': m_8(1), m_12(1), m_16(1), m_20(0), m_24(0), m_28(0), m_32(0), m_36(6), m_40(2), m_44(-1.5f), m_48(0) {}','{ m_8 = 1; m_12 = 1; m_16 = 1; m_20 = 0; m_24 = 0; m_28 = 0; m_32 = 0; m_36 = 6; m_40 = 2; m_44 = -1.5f; m_48 = 0; }',': m_48(0) { m_8 = 1; m_12 = 1; m_16 = 1; m_20 = 0; m_24 = 0; m_28 = 0; m_32 = 0; m_36 = 6; m_40 = 2; m_44 = -1.5f; }'):
   for pp in ('char*','u32'):
    for two in (0,1,2):
     if two==0: c=IN.replace('MM','Pr m_52;').replace('ININ',il)+'struct Tx : Ob { virtual void k(); Tx(); };\nTx::Tx() { }\n'
     elif two==1:
        c='struct Ob : RB { virtual void k(); Ob() {} };\n'+IN.replace('struct Ob : RB','struct Tx : Ob').replace('MM','Pr m_52;').replace('Ob() ININ','Tx();')+'Tx::Tx() '+il+'\n'
     else: 
        c=IN.replace('MM','').replace('ININ',il)+'struct Tx : Ob { Pr m_52; virtual void k(); Tx(); };\nTx::Tx() { }\n'
     O.append('#include "wkc2.h"\n'+rb+P+'\n'+c.replace('PP',pp)+'// as ._ZN2TxC1Ev 00b0c440\n')
r,D=bat.score('00b0c440',O,fl=['-O2']);print(r)
k=r.index(min(r)); bat.show('00b0c440',D[k],900); open(S+'/keep/hx_00b0c440.cpp','w').write(O[k]); print(O[k])
