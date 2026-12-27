from alt2 import R
import re,os
S=os.environ['S']; t=open(S+'/keep/hj_00f59a08.cpp').read()
R('00f59a08',[('Wc() { m_44 = g_0141e160[6]; m_48 = g_0141e160[6];',['Wc() : m_44(g_0141e160[6]), m_48(g_0141e160[6]) {','Wc() { const float* g = g_0141e160; m_44 = g[6]; m_48 = g[6];','Wc() { m_44 = gc(); m_48 = gc();','Wc() { m_44 = gd[1].z; m_48 = gd[1].z;','Wc() { m_44 = m_48 = g_0141e160[6];','Wc() : m_44(gd[1].z), m_48(gd[1].z) {','Wc() { sf(m_44, g_0141e160[6]); sf(m_48, g_0141e160[6]);']),
('struct Rj :',['static inline float gc() { return g_0141e160[6]; } struct GD { float x[2], z, w; }; extern GD gd[2] __asm__("g_0141e160"); static inline void sf(float& a, const float& b) { a = b; } struct Rj :'])],show=500)
u=open(S+'/keep/hj_00e41650.cpp').read()
lp=re.search(r'int i = a->m_size - 1; const int lo = .*?; for \(; i >= lo; i--\) \{',u).group(0)
R('00e41650',[(lp,['int i = a->m_size; const int lo = mx0(a->m_size - 20); while (--i >= lo) {','int i = a->m_size; const int lo = mx0(i - 20); while (--i >= lo) {','int i = a->m_size; const int lo = mx0(i - 20); for (;;) { i--; if (i < lo) break; ','int i = a->m_size - 1; const int lo = mx0(a->m_size - 20); while (i >= lo) {']),
('return a & ~(a >> 31);',['return a & (~a >> 31);','return a < 0 ? 0 : a;','return a > 0 ? a : 0;']),
('t->f != 0',['(int)t->f != 0','(u64)t->f != 0','t->gf()']),
('void ad(En* e)',['int gf() const { return f; } void ad(En* e)']),
('mxi(int a, int b) { return a > b ? a : b; }',['mxi(int a, int b) { return a < b ? b : a; }','mxi(int a, int b) { return b > a ? b : a; }'])],show=1500)
