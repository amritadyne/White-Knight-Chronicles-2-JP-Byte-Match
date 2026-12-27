from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00d92a68.cpp').read()
m=re.search(r'if \(s_v < 0\.0f\) s_v = 1\.0f - mr\(\); (.*?) \{ hkVc d;',s); o=m.group(1); print(o)
V=[]
for a in ('m_32 = a; m_48 = b;','m_32.q = a.q; m_48.q = b.q;'):
  for e in ('((float*)&m_32)[3] = %s; ((float*)&m_48)[3] = %s;','((float*)this)[11] = %s; ((float*)this)[15] = %s;','((float*)&m_32.q)[3] = %s; ((float*)&m_48.q)[3] = %s;','m_32.sw(%s); m_48.sw(%s);','((U4&)m_32).f[3] = %s; ((U4&)m_48).f[3] = %s;','((F4&)m_32).w = %s; ((F4&)m_48).w = %s;','*(float*)((char*)this + 44) = %s; *(float*)((char*)this + 60) = %s;'):
    for t in ('m_20 = r; const float t = m_16 + r; @;','m_20 = r; { const float t = m_16 + r; #; }'):
      x=e%('t','t'); y=x.split('; '); 
      V.append(a+' '+t.replace('@;',x).replace('#;',y[1].rstrip(';')+'; '+y[0]+';'))
W=[]
for v in V: W.append((v,0)); 
R('00d92a68',[(o,V),('void nz()',['void sw(float x) { ((float*)&q)[3] = x; } void nz()','void sw(float x) { ((U4*)this)->f[3] = x; } void nz()']),('struct hkVc {',['struct F4 { float x, y, z, w; }; union U4 { V4 q; float f[4]; }; struct hkVc {'])],show=2500)
