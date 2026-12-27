from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00c98cc0.cpp').read()
m0=re.search(r'const int m = [^;]*;',s).group(0)
me='struct Me : hkReferencedObject { virtual void a0();'
v=['(t.m_0 >> 7) | ((t.m_0 & 255) << 8)','(t.m_0 >> 7) | ((t.m_0 << 8) & 0xff00)','((t.m_0 << 8) & 0xff00) | (t.m_0 >> 7)','((t.m_0 & 255) << 8) + (t.m_0 >> 7)','((t.m_0 & 255) << 8) | (t.m_0 >> 7)','(u8)t.m_0 << 8 | t.m_0 >> 7','t.m_0 >> 7 | (u8)t.m_0 << 8']
V=['const int m = %s;'%x for x in v]+['int m = %s;'%x for x in v]+['const u32 m = %s;'%x for x in v]+['const int n = t.m_0; const int m = %s;'%x.replace('t.m_0','n') for x in v]
V+=['const int q = (t.m_0 & 255) << 8; const int m = q | (t.m_0 >> 7);','const int q = (t.m_0 & 255) << 8; const int m = (t.m_0 >> 7) | q;','const int q = t.m_0 >> 7; const int m = q | ((t.m_0 & 255) << 8);','int m = t.m_0 >> 7; m |= (t.m_0 & 255) << 8;','int m = (t.m_0 & 255) << 8; m |= t.m_0 >> 7;']
sz='const int sz = ((hkT2*)TM)->m_176[i]; '
R('00c98cc0',[(me,['struct Me : hkBaseObject { ']),(m0,V)],show=1500)
