import os,sys,re,itertools
S=os.environ['S']; import bat
O=[]
P='struct Pr { u32 a, b; Pr() { a = 0; b = 0; } };'
A='m_8 = 1; m_12 = 1; m_16 = 1; m_20 = 0; m_24 = 0; m_28 = 0; m_32 = 0; m_36 = 6; m_40 = 2; m_44 = -1.5f; m_48 = 0;'
F=[c for n in range(1,5) for c in itertools.combinations((20,24,28,32),n)]
F=[(20,24,28,32),(20,24,28),(24,28,32),(32,),(20,24)]
for f in F:
 mem=' '.join('%s m_%d;'%('float' if (i in f or i==44) else 'u32' if i==48 else 'int',i) for i in range(8,52,4))
 for od in (A,'m_48 = 0; '+A.replace(' m_48 = 0;',''),A.replace('m_44 = -1.5f;','').replace('m_32 = 0;','m_32 = 0; m_44 = -1.5f;')):
  for two in (0,1):
   if two: O.append('#include "wkc2.h"\nstruct RB { virtual void k(); int m_4; RB(); };\n%s\nstruct Ob : RB { virtual void k(); Ob() {} };\nstruct Tx : Ob { %s Pr m_52; virtual void k(); Tx(); };\nTx::Tx() { %s }\n// as ._ZN2TxC1Ev 00b0c440\n'%(P,mem,od))
   else:
    O.append('#include "wkc2.h"\nstruct RB { virtual void k(); int m_4; RB(); };\n%s\nstruct Ob : RB { virtual void k(); Ob() {} };\nstruct Tx : Ob { %s Pr m_52; virtual void k(); Tx(); };\nTx::Tx() : %s {}\n// as ._ZN2TxC1Ev 00b0c440\n'%(P,mem,re.sub(r'(m_\d+) = ([^;]*);',r'\1(\2),',od).rstrip(',')))
r,D=bat.score('00b0c440',O,fl=['-O2']); print(r)
k=r.index(min(r)); bat.show('00b0c440',D[k],900); open(S+'/keep/hx_00b0c440.cpp','w').write(O[k]); print(O[k])
