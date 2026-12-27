from gg import *
x=g('00dd0e58').replace(",CB+'",",HV+CB+'",1); print(x)
for a in ('00f77a38','00f77f78'):
    x=g(a); x=x.replace("QM+'","QM.replace('u8 m_40;','hkBool m_40;').replace('m_40 = 1;','@{sb}')+'")
    print(x[:-1]+",sb=['m_40 = true;','m_40.m_bool = 1;'])")
x=g('00ef7c78').replace("HV+AMB","HV+HW+AMB").replace('struct P0 { u32 z[8];','struct P0 { u64 z[4];').replace('struct Pi : P0 { hkV a, b, c; }','struct Pi : P0 { hkW a, b, c; }')
print(x)
print(g('00db33a0'));print(g('00dd2028'))
print(g('00d825b8').replace('extern const float g_01433c8c;','extern float g_01433c8c;'))
