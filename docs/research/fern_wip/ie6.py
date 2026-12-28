from ie2 import *; import itertools
E1=['@a1.en = false;','@a1.f4 = 0.01f;','@a1.f8 = 0.02f;']; E3=['@a3.en = 1;']; E4=['@a4.en = 2;']; E2=['@a2.en = false;','@a2.i8 = 0.0f;','@a2.i4 = 0.0f;']; E6=['@a6.m_enabled = false;']
D={'1':E1,'3':E3,'4':E4,'2':E2}
AS='struct Atoms { hkpSetLocalTransformsConstraintAtom a0; At9 a1; At8 a2; At7 a3; At7 a4; hkpSetLocalRotationsConstraintAtom a5; hkpSetupStabilizationAtom a6; } __attribute__((aligned(16)));'; assert AS in t1
NA='hkpSetLocalRotationsConstraintAtom() : hkpConstraintAtom(4) {}'
X={'0':t1}
X['arr']=t1.replace('At7 a3; At7 a4;','At7 a34[2];').replace
y=t1.replace('hkpConstraintAtom(int type) : m_type(type) {}','hkpConstraintAtom(int type) : m_type(type) {} hkpConstraintAtom() {}')
X={'0':t1,'body45':y.replace(NA,'hkpSetLocalRotationsConstraintAtom() {}').replace('At7 a4;','struct Av : hkpConstraintAtom { u8 en; }; Av a4;').replace('BODY','m_atoms.a4.m_type = 7; m_atoms.a5.m_type = 4; BODY'),
 'at45':y.replace(NA,'hkpSetLocalRotationsConstraintAtom() {}').replace('At7 a4;','struct Av : hkpConstraintAtom { u8 en; }; Av a4;').replace('BODY','BODY').replace('hkpSetupStabilizationAtom a6; }','hkpSetupStabilizationAtom a6; Atoms() { a4.m_type = 7; a5.m_type = 4; } }'),
 'nest':t1.replace('At7 a4; hkpSetLocalRotationsConstraintAtom a5;','struct Ns { At7 a4; hkpSetLocalRotationsConstraintAtom a5; }; Ns ns;').replace('BODY','BODY')}
init('00e5c8e4',B1(I1)); J=[]
for k,x in X.items():
  if k=='nest': continue
  for o in itertools.permutations('1234'):
    for v in range(5):
      for l in (0,1):
        L=sum((D[c] for c in o[:v]),[])+I1[:4]+sum((D[c] for c in o[v:]),[]); L=L+E6 if l else E6+L
        J.append((x.replace('BODY',' '.join(L).replace('@','m_atoms.')),(k,''.join(o),v,l)))
ev(J,out='hp/ie6',top=10)
