from alt2 import R
o4='o(0) = x * m; o(1) = y * m; o(2) = z * m; o(3) = R;'
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00f9bd90.cpp').read()
i=s.index(o4); j=s.index('-o(3);',i)+6; T=s[i:j]
def refs(d): return d+' '+T.replace('o(0)','a0').replace('o(1)','a1').replace('o(2)','a2').replace('o(3)','a3')
R('00f9bd90',[('const u32 pt','const int pt') if 0 else ('const u32 pt',['const int pt']),(T,[
 refs('float& a0 = o(0); float& a1 = o(1); float& a2 = o(2); float& a3 = o(3);'),
 refs('float* q_ = (float*)o_; float& a0 = q_[0]; float& a1 = q_[1]; float& a2 = q_[2]; float& a3 = q_[3];'),
 T.replace('o(','at(o_, ')]),('void f(',['static inline float& at(V4x* v, int i) { return ((float*)v)[i]; }\nvoid f(','static inline float& at(V4x* v, int i) { return *((float*)v + i); }\nvoid f('])],)
R('00e7a508',[('if (m_8 >= 0) c.ac(3, "SectorPtrs", m_0, m_4 * 4, fn_00cd9adc(m_8 * 4));',['if (m_8 >= 0) { const int a = fn_00cd9adc(m_8 * 4); c.ac(3, "SectorPtrs", m_0, m_4 * 4, a); }','{ const int n = m_8; if (n >= 0) { const int a = fn_00cd9adc(n * 4); c.ac(3, "SectorPtrs", m_0, m_4 * 4, a); } }'])])
R('00e375e8',[('Bo* a = gb(m.m_16); Bo* b = gb(m.m_20);',['Bo* b = gb(m.m_20); Bo* a = gb(m.m_16);','const Cl* cb = m.m_20; const Cl* ca = m.m_16; Bo* b = gb(cb); Bo* a = gb(ca);']),
 ('if (a->m_200 == b->m_200) { s = a->m_200; s->m_f = 1; } else if (a->m_232 == 5) s = b->m_200; else if (b->m_232 == 5) s = a->m_200; else { Is* x = a->m_200; Is* y = b->m_200;',['s = a->m_200; Is* y = b->m_200; if (s == y) { s->m_f = 1; } else if (a->m_232 == 5) s = y; else if (b->m_232 == 5) { } else { Is* x = s;','Is* y = b->m_200; s = a->m_200; if (s == y) { s->m_f = 1; } else if (a->m_232 == 5) s = y; else if (b->m_232 != 5) { Is* x = s;','Is* x = a->m_200; Is* y = b->m_200; if (x == y) { s = x; s->m_f = 1; } else if (a->m_232 == 5) s = y; else if (b->m_232 == 5) s = x; else {'])])
