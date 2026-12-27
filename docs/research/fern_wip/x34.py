from alt2 import R
import re
KD='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
rd=lambda a: open(KD%a).read()
s=rd('00df762c')
w='Wd* w = b->m_8; if (w && w->m_144)' if 'Wd* w' in s else 'if (b->m_8 && b->m_8->m_144)'
R('00df762c',[(w,['if (b->m_8 && b->m_8->m_144)','if (b->m_8 != 0 && b->m_8->m_144 != 0)']),('fn_00e05dc8(b->m_8, o)',['fn_00e05dc8(b->m_8, *(const Op*)&o)'])  ,('void f(Rb* b, const V3& v) {',['void f(Rb* b, const V3& v_) { const V3& v = (const V3&)v_;','void f(Rb* b_, const V3& v) { Rb* const b = b_;'])])
s=rd('00ca49cc'); i=s.index('SR::SR('); j=s.index('// as')
B=['m_8(-1), m_16(true) { HB& h = m_16; m_12 = fn_00bcc110(n, "rb"); h = m_12 != 0; }','m_16(true), m_8(-1) { m_12 = fn_00bcc110(n, "rb"); m_16 = m_12 != 0; }','m_8(-1), m_16(true) { m_12 = fn_00bcc110(n, "rb"); m_16.st(m_12 != 0); }','m_8(-1) { HB& h = m_16; h.st(true); m_12 = fn_00bcc110(n, "rb"); h.st(m_12 != 0); }','m_8(-1) { m_16 = true; m_12 = fn_00bcc110(n, "rb"); m_16 = m_12 != 0; }','m_8(-1) { m_16.st(true); m_12 = fn_00bcc110(n, "rb"); m_16.st(m_12 != 0); }','m_8(-1) { char* h = &m_16.b; *h = 1; m_12 = fn_00bcc110(n, "rb"); *h = m_12 != 0; }','m_8(-1), m_16(true) { char* h = &m_16.b; m_12 = fn_00bcc110(n, "rb"); *h = m_12 != 0; }']
E=['struct HB { char b; HB() {} HB(bool x) { b = x; } HB(const HB& o) { b = o.b; } void st(bool x) { b = x; } %s }; '%q for q in ('','HB& operator=(bool x) { b = x; return *this; }','void operator=(const HB& o) { b = o.b; }')]
t=s[:i].replace('hkBool m_16','HB m_16')
R('00ca49cc',[(s[:i],[t.replace('extern "C" void* fn_00bcc110',e+'extern "C" void* fn_00bcc110') for e in E]),(s[i:j],['SR::SR(const char* n) : '+b+'\n' for b in B])])
