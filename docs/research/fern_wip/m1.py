from hj import *
MOT='''struct hkpConstraintMotor : hkReferencedObject { @{ty} m_type; hkpConstraintMotor() @{cm} virtual ~hkpConstraintMotor() {} virtual void motor() const; };
struct hkpLimitedForceConstraintMotor : hkpConstraintMotor { float m_minForce, m_maxForce; @{lc} virtual ~hkpLimitedForceConstraintMotor() {} @{lm} virtual void lf(); };
'''
O=dict(ty=['s8','u8','hkBool8'][:2],cm=[': m_type(0) {}','{ m_type = 0; }'],lc=['hkpLimitedForceConstraintMotor() {}',''],
 lm=['void setMaxForce(float f) { m_maxForce = f; m_minForce = -f; }','void setMaxForce(float f) { m_minForce = -f; m_maxForce = f; }','void setMaxForce(float f) { float m = -f; m_maxForce = f; m_minForce = m; }'],
 S1=['m_type = @{N};'],S2=['setMaxForce(1e6f);','m_minForce = -1e6f; m_maxForce = 1e6f;','m_maxForce = 1e6f; m_minForce = -1e6f;'])
import sys
T=float(sys.argv[1])
o=dict(O,N=['4'],P=['F f','F f = 0','void* f'][:1],il=[': m_func(f)',': m_func(f), m_user(u)',''],bd=['@{S1} @{S2} m_user = u;','@{S1} m_func = f; m_user = u; @{S2}','@{S1} m_func = f; @{S2} m_user = u;','@{S2} @{S1} m_func = f; m_user = u;','m_user = u; @{S2} @{S1}','@{S1} m_user = u; @{S2}','@{S2} m_user = u; @{S1}','m_func = f; m_user = u; @{S2} @{S1}','m_func = f; @{S2} m_user = u; @{S1}'],V=['','virtual ~hkpCallbackConstraintMotor() {}'],ut=['void*','u32'])
go('00e65b04','._ZN26hkpCallbackConstraintMotorC1EPFvvE@{ut}'.replace('@{ut}','Pv'),MOT+'''typedef void (*F)(); struct hkpCallbackConstraintMotor : hkpLimitedForceConstraintMotor { @{ut} m_user; F m_func; hkpCallbackConstraintMotor(F f, void* u); virtual void step(); @{V} };
hkpCallbackConstraintMotor::hkpCallbackConstraintMotor(F f, void* u) @{il} { @{bd} }'''.replace('= u;','= (@{ut})u;').replace('m_user(u)','m_user((@{ut})u)'),{k:[x.replace('= u;','= (@{ut})u;').replace('m_user(u)','m_user((@{ut})u)') for x in v] for k,v in o.items()},T,[('._ZN26hkpCallbackConstraintMotorC2EPFvvEPv','00e65b54')])
