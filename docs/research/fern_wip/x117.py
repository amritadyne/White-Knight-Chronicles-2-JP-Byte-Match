from alt2 import R
import re,os
t=open(os.environ['S']+'/keep/hj_00e51c50.cpp').read()
z=re.search(r'if \((\S+) == 0\.0f && (\S+) == 0\.0f\) \{ \S+ = 1\.0f; \S+ = 1\.0f; \}',t); Z=z[0]; print(Z)
op='float& operator()(int i) { return ((float*)&q)[i]; }'
W=['float& a = %s; float& b = %s; if (a == 0.0f && b == 0.0f) { a = 1.0f; b = 1.0f; }','float* a = &%s; float* b = &%s; if (*a == 0.0f && *b == 0.0f) { *a = 1.0f; *b = 1.0f; }','float& a = %s; if (a == 0.0f) { float& b = %s; if (b == 0.0f) { a = 1.0f; b = 1.0f; } }','if (%s == 0.0f && %s == 0.0f) { m->m_32(3) = 1.0f; m->m_48(3) = 1.0f; }']
V=[w%('m->m_32(3)','m->m_48(3)') for w in W]+[w%('m->w0()','m->w1()') for w in W]
R('00e51c50',[(Z,V),(op,['float& operator()(int i) { union UF { V4 q; float f[4]; }; return ((UF*)&q)->f[i]; }','float& operator()(int i) { return *((float*)&q + i); }','float& operator()(int i) { union UF { V4 q; float f[4]; }; return ((UF*)this)->f[i]; }']),('Md() {',['float& w0() { return m_32(3); } float& w1() { return m_48(3); } Md() {'])],show=900)
