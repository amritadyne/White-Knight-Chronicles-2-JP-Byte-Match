from alt2 import R
A='{ const Di::R& r = in.d->m_t[e->m_1]; if (r.m_12) r.m_12(e, cur + n, in, c); cur += e->m_3; }'
R('00e7a508',[
 ('Se** m_0; int m_4;',['struct SA { Se** d; int n; int c; Se* const& operator[](int i) const { return d[i]; } Se** b() const { return d; } } m_0; int xx;']) if 0 else
 (A,[A.replace('cur + n','(void*)(n + (u32)cur)'),A.replace('cur + n','&cur[n]'),A.replace('cur + n','(void*)((u32)n + (u32)cur)'),A.replace('cur + n','(char*)e + n')]),
 ('int n; case 4',['u32 n; case 4','long n; case 4']),
 ('ac(int t, const char* n, const void* p, int u, int a)',['ac(int t, const char* n, const void* p, u32 u, int a)','ac(int t, const char* n, const void* p, u32 u, u32 a)']),
 ('if (m_8 >= 0) { const int a = fn_00cd9adc(m_8 * 4); c.ac(3, "SectorPtrs", m_0, m_4 * 4, a); }',['if (m_8 >= 0) { const int a = fn_00cd9adc(m_8 * 4); Co& k = c; k.ac(3, "SectorPtrs", &m_0[0], m_4 * 4, a); }'])])
