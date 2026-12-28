from hv1 import *; from cds import *; from mvd import *
h=open('src/game/hkpHingeConstraintData_2_ctor.cpp').read(); HD=h[:h.index('struct hkpHingeConstraintData : ')]
HD=HD.replace('struct hkpConstraintData : ','''struct hkpSetLocalRotationsConstraintAtom : hkpConstraintAtom { hkRotation m_rotationA __attribute__((aligned(16))); hkRotation m_rotationB; hkpSetLocalRotationsConstraintAtom() : hkpConstraintAtom(4) {} };
struct hkpConstraintData : ''')
import sys
t1=HD+'''
struct At9 : hkpConstraintAtom { u8 en; float f4, f8; At9() : hkpConstraintAtom(9) {} };
struct At8 : hkpConstraintAtom { u8 en; float i4, i8; At8() : hkpConstraintAtom(8) {} };
struct At7 : hkpConstraintAtom { u8 en; At7() : hkpConstraintAtom(7) {} };
struct Dt : hkpConstraintData { struct Atoms { hkpSetLocalTransformsConstraintAtom a0; At9 a1; At8 a2; At7 a3; At7 a4; hkpSetLocalRotationsConstraintAtom a5; hkpSetupStabilizationAtom a6; } __attribute__((aligned(16))); Atoms m_atoms; Dt(); virtual void k1(); };
Dt::Dt() { BODY }
// as ._ZN2DtC1Ev 00e5c8e4
'''
def B1(L): return t1.replace('BODY',' '.join(L).replace('@','m_atoms.'))
I1=['@a5.m_rotationA.setIdentity();','@a5.m_rotationB.setIdentity();','@a0.m_transformA.setIdentity();','@a0.m_transformB.setIdentity();','@a1.en = false;','@a1.f4 = 0.01f;','@a1.f8 = 0.02f;','@a3.en = 1;','@a4.en = 2;','@a2.en = false;','@a2.i8 = 0.0f;','@a2.i4 = 0.0f;','@a6.m_enabled = false;']
if __name__=='__main__':
  s,l=mvd('00e5c8e4',I1,B1,secs=70,out='hp/ie1'); print(l); show(s,w=150); raw(s,n=0,m=30)
