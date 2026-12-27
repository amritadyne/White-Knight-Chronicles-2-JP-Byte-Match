from hj import *
from m1b import *
import sys
which=sys.argv[2:]; T=float(sys.argv[1])
def ch(xs):  # all orders of statements
    import itertools; return [' '.join(p) for p in itertools.permutations(xs)]
C=dict(sm=SM,ty=['s8','u8'],cm=CM,lc=LC,lm=LM,S2=S2)
if '1' in which:
    go('00e65b04','._ZN2CMC1Ejj',MOT+'struct CM : hkpLimitedForceConstraintMotor { @{ut} m_20; @{ut} m_24; CM(u32 a, u32 b); virtual void step(); @{V} };\nCM::CM(u32 a, u32 b) @{il} { @{bd} }',
     dict(C,V=['','virtual ~CM() {}'],ut=['u32'],il=['',': m_24(a)',': m_20(b)',': m_20(b), m_24(a)'],bd=ch(['m_type = 4;','@{S2}','m_20 = b;','m_24 = a;'])+ch(['m_type = 4;','@{S2}','m_20 = b;'])+ch(['m_type = 4;','@{S2}','m_24 = a;'])+ch(['m_type = 4;','@{S2}'])),T,[('._ZN2CMC2Ejj','00e65b54')])
if '2' in which:
    go('00e65cd0','._ZN2PMC1Ev',MOT+'struct PM : hkpLimitedForceConstraintMotor { float m_tau, m_damping, m_prop, m_const; PM(); virtual void step(); @{V} };\nPM::PM() { @{bd} }',
     dict(C,V=['','virtual ~PM() {}'],z=['1','1.0f'],bd=ch(['m_type = 1;','@{S2}','m_tau = 0.8f;','m_damping = 1.0f;','m_prop = 2.0f;','m_const = 1.0f;'])),T,[('._ZN2PMC2Ev','00e65d30')])
if '3' in which:
    go('00e65eac','._ZN2SMC1Efff',MOT+'struct SM : hkpLimitedForceConstraintMotor { float m_springConstant, m_springDamping; SM(float a, float b, float c); virtual void step(); @{V} };\nSM::SM(float a, float b, float c) @{il} { @{bd} }',
     dict(C,S2=[x.replace('1e6f','c') for x in S2],il=['',': m_springConstant(a), m_springDamping(b)'],V=['','virtual ~SM() {}'],bd=ch(['m_type = 3;','@{S2}','m_springConstant = a;','m_springDamping = b;'])+ch(['m_type = 3;','@{S2}'])),T,[('._ZN2SMC2Efff','00e65fa0')])
if '4' in which:
    go('00e65ef8','._ZN2SMC1Ev',MOT+'struct SM : hkpLimitedForceConstraintMotor { float m_springConstant, m_springDamping; SM(); virtual void step(); @{V} };\nSM::SM() @{il} { @{bd} }',
     dict(C,il=['',': m_springConstant(0), m_springDamping(0)'],V=['','virtual ~SM() {}'],bd=ch(['m_type = 3;','@{S2}','m_springConstant = 0;','m_springDamping = 0;'])+ch(['m_type = 3;','@{S2}'])+ch(['m_type = 3;','@{S2}','m_springDamping = m_springConstant = 0;'])),T,[('._ZN2SMC2Ev','00e65f4c')])
