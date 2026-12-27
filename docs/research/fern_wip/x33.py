from alt2 import R
import re
KD='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
rd=lambda a: open(KD%a).read()
for a,sy,o in (('00de4b6c','._Z1fPK2OwPKvP2Cb','tm("Et");'),('00cf8718','._Z1fPKvPKcS0_S2_','Hd x(r, a);')):
    t=re.sub(r'// as \S+','// as '+sy,rd(a)); open(KD%a,'w').write(t)
    R(a,[(o,[o+' '])])
R('00fd4578',[('m_0 += n;',['m_0 -= -n;','m_0 = (int)((long)n + m_0);','m_0 = n + *(volatile int*)&m_0;','m_0 = n - -m_0;','static_cast<int&>(m_0) = n + m_0;','{ int& q = m_0; q = n + q; }','{ int q = n; q += m_0; m_0 = q; }','m_0 = (int)((u32)n + (u32)m_0);','m_0 = m_0 + n;'])] if 'm_0 += n;' in rd('00fd4578') else [('n',['n'])])
s=rd('00ca49cc')
HB='struct HB { char b; HB() {} HB(bool x) { b = x; } HB(const HB& o) { b = o.b; } @ operator bool() const { return b != 0; } }; '
R('00ca49cc',[('extern "C" void* fn_00bcc110',[HB.replace('@','')+'extern "C" void* fn_00bcc110',HB.replace('@','HB& operator=(bool x) { b = x; return *this; }')+'extern "C" void* fn_00bcc110',HB.replace('@','void operator=(const HB& o) { b = o.b; }')+'extern "C" void* fn_00bcc110']),
 ('hkBool m_16;',['HB m_16;']),
 ('m_8(-1), m_16(true) {',['m_8(-1), m_16(true) { HB& h = m_16; ','m_16(true) { m_8 = -1; ','m_8(-1) { HB& h = m_16; h = true; ','m_8(-1) { HB& h = m_16; h.b = 1; ']),
 ('m_16 = m_12 != 0;',['h = m_12 != 0;','h.b = m_12 != 0;'])])
s=rd('00df762c'); c=re.search(r'for \(int i = 0.*?\[i\];|o\.v = \(const V3f&\)v;|o\.v\.x = .*?z;',s).group(0)
R('00df762c',[('b->m_224.li(v)',['((Mo*)(u32)&b->m_224)->li(v)','((Mo*)((char*)b + 224))->li(v)']),(c,['o.v.x = v.x; o.v.y = v.y; o.v.z = v.z;','const float x = v.x, y = v.y, z = v.z; o.v.x = x; o.v.y = y; o.v.z = z;','((float*)&o.v)[0] = v.x; ((float*)&o.v)[1] = v.y; ((float*)&o.v)[2] = v.z;'])])
