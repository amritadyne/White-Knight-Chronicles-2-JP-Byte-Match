import os,sys,re,itertools
S=os.environ['S']; import bat
def T(a,O,w=900):
  r,D=bat.score(a,O,fl=['-O2']); print(a,r)
  k=r.index(min(r)); bat.show(a,D[k],w); open(S+('/keep/hx_%s.cpp'%a if r[k] else '/gm/x3_%s.cpp'%a),'w').write(O[k]); return O[k]
H='#include "wkc2.h"\n'
R='struct RB { virtual void k(); int m_4; RB(); };\n'
P2='struct Pr { u32 a, b; Pr() { a = 0; b = 0; } };\n'
P3='struct Ar { u32 a, b, c; Ar() { a = 0; b = 0; c = 0; } };\n'
P3b='struct Ar { u32 a, b, c; Ar() { c = 0; a = 0; b = 0; } };\n'
O=[]
M=' '.join('m_%d = %s;'%(16+4*i,'1' if i in(0,1,2,3) and 0 else '0') for i in range(0))
def mat(ones,lo,hi): return ' '.join('m_%d = %s;'%(k,'1.0f' if k in ones else '0.0f') for k in range(lo,hi,4))
fl=' '.join('float m_%d;'%k for k in range(16,80,4))
col=[16,32,48,64,20,36,52,68,24,40,56,72,28,44,60,76]
for p3 in (P3,P3b,P3.replace('c;','c;').replace('u32 a','u32 a')):
 for order in (range(16,80,4),col):
  ones=(16,20,24,28)
  ini=' '.join('m_%d = %s;'%(k,'1.0f' if k in ones else '0.0f') for k in order)
  for mt in (0,1):
   if mt: body='struct Mt { %s Mt() { %s } };\n'%(fl,ini); mem='Mt m_16;'; ct=''
   else: body='';mem=fl;ct=ini
   for nb in (0,1):
     NB='struct NB : RB { Pr m_8; virtual void k(); NB() {} };\nstruct NO : NB { virtual void k(); NO() {} };\n'
     O.append(H+R+P2+p3+body+NB+'struct Tx : NO { %s Ar m_80; Ar m_92; virtual void k(); Tx(); };\nTx::Tx() { %s }\n// as ._ZN2TxC1Ev 00b0d3e8\n'%(mem,ct))
T('00b0d3e8',O)
O=[]
for vt in ('vector float','__attribute__((aligned(16))) V4'):
 for ini in ('m_32 = Z; m_48 = Z;',):
  for c in ('m_16 = -1;',):
   for u in ('Pr m_64; Pr m_72; u32 m_80;','Pr m_64; Ar m_72;'):
    for NO in (0,1):
     vs='struct V2 { vector float a; vector float b; V2() { a = (vector float)(0); b = (vector float)(0); } };\nstruct V1 { vector float a; V1() { a = (vector float)(0); } };\n'
     for vv in ('V2 m_32;','V1 m_32; V1 m_48;'):
      for c in ('Tx() : m_16(-1) {}','Tx() { m_16 = -1; }'):
       NB='struct NB : RB { Pr m_8; virtual void k(); NB() {} };\nstruct NO : NB { virtual void k(); NO() {} };\n'
       O.append(H+R+P2+P3+vs+NB+'struct Tx : NO { int m_16; %s %s virtual void k(); Tx(); };\nTx::%s\n// as ._ZN2TxC1Ev 00b0d338\n'%(vv,u,c))
T('00b0d338',list(dict.fromkeys(O)))
