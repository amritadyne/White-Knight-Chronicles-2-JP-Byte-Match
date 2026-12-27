from hj import *
T=float(sys.argv[1]); W=sys.argv[2:]
t=open('/home/user/land/src/game/hkpHingeConstraintData_2_ctor.cpp').read()
PRE_=t[:t.index('struct hkpHingeConstraintData : ')].replace('#include "wkc2.h"','').replace('#include <altivec.h>','')
assert 'struct hkpConstraintAtom' in PRE_
PRE_+='''struct MotA { };
struct hkpSetLocalRotationsAtom : hkpConstraintAtom { hkRotation m_rotationA __attribute__((aligned(16))); hkRotation m_rotationB; hkpSetLocalRotationsAtom() : hkpConstraintAtom(4) {} };
'''
def both(s,a): return [(s.replace('C1E','C2E'),a)]
if '1' in W: # wheel
    go('00e5c8e4','._ZN2WHC1Ev',PRE_.replace('hkpSetLocalTransformsConstraintAtom() : hkpConstraintAtom(2) {}','hkpSetLocalTransformsConstraintAtom() : hkpConstraintAtom(2) @{e0}').replace('hkpSetLocalRotationsAtom() : hkpConstraintAtom(4) {}','hkpSetLocalRotationsAtom() : hkpConstraintAtom(4) @{e5}').replace('hkpConstraintData() : m_userData(0) {}','hkpConstraintData() @{cd}').replace('    hkpConstraintAtom(int type) : m_type(type) {}','    hkpConstraintAtom(int type) @{ca}')+"""struct LinLim : hkpConstraintAtom { u8 m_axis; float m_min, m_max; LinLim() : hkpConstraintAtom(9) @{e1} };
struct LinSoft : hkpConstraintAtom { u8 m_axis; float m_tau, m_damping; LinSoft() : hkpConstraintAtom(8) @{e2} };
struct Lin : hkpConstraintAtom { u8 m_axis; Lin() : hkpConstraintAtom(7) @{e3} };
struct Ang2 : hkpConstraintAtom { u8 m_axis; Ang2() : hkpConstraintAtom(12) @{e4} };
struct WH : hkpConstraintData { struct At { hkpSetLocalTransformsConstraintAtom m_t; LinLim m_ll; LinSoft m_ls; Lin @{li}; hkpSetLocalRotationsAtom m_r; Ang2 m_a; @{ac} } __attribute__((aligned(16)));
  At m_atoms; @{tl} WH(); virtual void k1(); };
WH::WH() { @{ref} @{P} }""",dict(cd=[': m_userData(0) {}','{ m_userData = 0; }'],ca=[': m_type(type) {}','{ m_type = type; }'],ref=['','At& a = m_atoms;'],ma=['m_atoms'],tl=['','hkVector4 m_x; hkVector4 m_y;'],ac=['','At() {}','At() { m_ll.m_axis = 0; m_l1.m_axis = 1; }'],li=['m_l1, m_l2'],e0=['{}'],e1=['{}','{ m_axis = 0; }'],e2=['{}','{ m_axis = 0; }','{ m_tau = 0; m_damping = 0; }'],e3=['{}'],e4=['{}'],e5=['{}'],P=Perm([x for x in ('m_atoms.m_ll.m_axis = 0;','m_atoms.m_ll.m_min = -0.5f;','m_atoms.m_ll.m_max = 0.5f;','m_atoms.m_l1.m_axis = 1;','m_atoms.m_l2.m_axis = 2;','m_atoms.m_ls.m_axis = 0;','m_atoms.m_ls.m_damping = 0;','m_atoms.m_ls.m_tau = 0;','m_atoms.m_r.m_rotationA.setIdentity();','m_atoms.m_r.m_rotationB.setIdentity();','m_atoms.m_t.m_transformA.m_rotation.setIdentity();','m_atoms.m_t.m_transformA.m_translation.setZero4();','m_atoms.m_t.m_transformB.m_rotation.setIdentity();','m_atoms.m_t.m_transformB.m_translation.setZero4();','m_atoms.m_a.m_axis = 0;')])),T,both('._ZN2WHC1Ev','00e5ca98'),hk='')
if '2' in W: # ragdoll limits
    go('00e60e60','._ZN2RLC1Ev',PRE_+'''struct Tw : hkpConstraintAtom { u8 m_en; u8 m_ax; u8 m_ref; float m_min, m_max, m_tau; Tw() : hkpConstraintAtom(15) @{e1} };
struct Co : hkpConstraintAtom { u8 m_en; u8 m_ax; u8 m_ref; u8 m_mode; u8 m_off; float m_min, m_max, m_tau; Co() : hkpConstraintAtom(16) @{e2} };
struct RL : hkpConstraintData { struct At { hkpSetLocalRotationsAtom m_r; Tw m_tw; Co m_co; Co m_pl; } __attribute__((aligned(16)));
  At m_atoms; RL(); virtual void k1(); };
RL::RL() { @{P} }''',dict(e1=['{ m_en = 1; }','{}'],e2=['{ m_en = 1; m_off = 0; }','{ m_off = 0; m_en = 1; }',': m_en(1), m_off(0) {}'],P=Perm(['m_atoms.m_r.m_rotationA.setIdentity();','m_atoms.m_r.m_rotationB.setIdentity();']+['m_atoms.'+x for x in ('m_tw.m_ax = 0;','m_tw.m_ref = 1;','m_tw.m_min = -0.5235988f;','m_tw.m_max = 0.5235988f;','m_tw.m_tau = 0.8f;','m_co.m_ax = 0;','m_co.m_ref = 0;','m_co.m_mode = 0;','m_co.m_off = 16;','m_co.m_min = -100.0f;','m_co.m_max = 1.0f;','m_co.m_tau = 0.8f;','m_pl.m_ax = 0;','m_pl.m_ref = 1;','m_pl.m_mode = 1;','m_pl.m_min = -0.025f;','m_pl.m_max = 0.025f;','m_pl.m_tau = 0.8f;')])),T,both('._ZN2RLC1Ev','00e60fb4'),hk='')
if '3' in W: # limited hinge
    go('00e573c0','._ZN2LHC1Ev',PRE_+'''struct Mo : hkpConstraintAtom { u8 m_en; u8 m_axis; u16 a4, a6, a8; float a12; void* a16; Mo() : hkpConstraintAtom(18) @{c1} };
struct Fr : hkpConstraintAtom { u8 m_en; u8 m_first; u8 m_num; float m_f; Fr() : hkpConstraintAtom(17) @{c2} };
struct Li : hkpConstraintAtom { u8 m_en; u8 m_ax; float m_min, m_max, m_tau; Li() : hkpConstraintAtom(14) { m_en = 1; } };
struct LH : hkpConstraintData { struct At { hkpSetLocalTransformsConstraintAtom m_t; Mo m_m; Fr m_f; Li m_l; hkpSetupStabilizationAtom m_s; hkpBallSocketConstraintAtom m_b; } __attribute__((aligned(16)));
  At m_atoms; LH(); virtual void k1(); };
LH::LH() { @{P} }''',dict(c1=['{ m_en = 1; a4 = 0; a6 = 0; }',': m_en(1), a4(0), a6(0) {}','{ m_en = 1; a6 = 0; a4 = 0; }'],c2=['{ m_en = 1; m_num = 1; }','{ m_num = 1; m_en = 1; }',': m_en(1), m_num(1) {}'],P=Perm(['m_atoms.m_t.m_transformA.setIdentity();','m_atoms.m_t.m_transformB.setIdentity();']+['m_atoms.'+x for x in ('m_s.m_enabled = 0;','m_l.m_ax = 0;','m_l.m_min = -3.14159265f;','m_l.m_max = 3.14159265f;','m_l.m_tau = 1.0f;','m_f.m_first = 0;','m_f.m_num = 1;','m_f.m_f = 0;','m_m.a4 = 64;','m_m.a6 = 68;','m_m.a8 = 16;','m_m.m_en = 0;','m_m.a12 = 0;','m_m.a16 = 0;','m_m.m_axis = 0;')])),T,both('._ZN2LHC1Ev','00e575f4'),hk='')

if '4' in W: # prismatic
    go('00e5ad5c','._ZN2PRC1Ev',PRE_+"""struct LMo : hkpConstraintAtom { u8 m_en; u8 m_ax; u16 a4, a6; float a8; void* a12; LMo() : hkpConstraintAtom(11) @{c1} };
struct LFr : hkpConstraintAtom { u8 m_en; u8 m_ax; float m_f; LFr() : hkpConstraintAtom(10) { m_en = 1; } }; struct Ang : hkpConstraintAtom { u8 m_a, m_n; Ang() : hkpConstraintAtom(13) {} };
struct Lin : hkpConstraintAtom { u8 m_axis; Lin() : hkpConstraintAtom(7) {} }; struct LinLim : hkpConstraintAtom { u8 m_axis; float m_min, m_max; LinLim() : hkpConstraintAtom(9) {} };
struct PR : hkpConstraintData { struct At { hkpSetLocalTransformsConstraintAtom m_t; LMo m_m; LFr m_f; Ang m_a; Lin m_l1, m_l2; LinLim m_ll; } __attribute__((aligned(16)));
  At m_atoms; PR(); virtual void k1(); };
PR::PR() { @{P} }""",dict(c1=['{ m_en = 1; a4 = 0; a6 = 0; }',': m_en(1), a4(0), a6(0) {}','{ m_en = 1; a6 = 0; a4 = 0; }','{ m_en = 1; a4 = 0; a6 = 0; a8 = 0; a12 = 0; }','{ m_en = 1; m_ax = 0; a4 = 0; a6 = 0; a8 = 0; a12 = 0; }'],P=Perm(['m_atoms.m_t.m_transformA.setIdentity();','m_atoms.m_t.m_transformB.setIdentity();']+['m_atoms.'+x for x in ('m_ll.m_axis = 0;','m_ll.m_min = -3.40282e38f;','m_f.m_ax = 0;','m_ll.m_max = 3.40282e38f;','m_f.m_f = 0;','m_m.m_en = 0;','m_m.a8 = 0;','m_m.a12 = 0;','m_m.m_ax = 0;','m_a.m_a = 0;','m_m.a4 = 64;','m_m.a6 = 68;','m_a.m_n = 3;','m_l1.m_axis = 1;','m_l2.m_axis = 2;')])),T,both('._ZN2PRC1Ev','00e5aee8'),hk='')
if '5' in W: # point to path
    go('00e59f58','._ZN2PPC1Ev',PRE_+"""enum E16 { E0, E1 }; struct A2 { @{at} m_type; @{ac} }; struct Br : A2 { void* f; void* d; @{bc} void init(hkpConstraintData* d) __asm__("fn_00e551d4"); };
struct PP : hkpConstraintData { @{ab} Br m_b; @{ae} void* m_24; float m_28; u8 m_32; hkTransform m_t0 __attribute__((aligned(16))); hkTransform m_t1; PP(); virtual void k1(); };
PP::PP() @{I} { @{P} }""",dict(at=['u16','s16'],ac=['A2(int t) : m_type(t) {}','A2(int t) { m_type = t; }','A2(u16 t) : m_type(t) {}'],bc=['Br() : A2(1) {}'],ab=['struct Ats { Ats() {}','struct Ats {','struct Ats { u32 kk[0];'],ae=['} m_at;'],I=['',': m_24(0)',': m_24(0), m_28(0)',': m_24(0), m_28(0), m_32(1)'],P=Perm(['m_24 = 0;','m_28 = 0;','m_32 = 1;','m_t0.setIdentity();','m_t1.setIdentity();','m_at.m_b.init(this);'])),T,both('._ZN2PPC1Ev','00e5a194'),hk='')
