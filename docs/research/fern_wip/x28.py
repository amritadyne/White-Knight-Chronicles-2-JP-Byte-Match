from alt2 import R
R('00e7a508',[('const Se* s = m_0[i]; char* cur = (char*)s + 16; const int n = s->m_0 + 16; char* end = (char*)s + n;',[
 'Se* s = m_0[i]; char* cur = (char*)s + 16; char* end = (char*)s + (s->m_0 + 16);',
 'Se* s = m_0[i]; char* end = (char*)s + (s->m_0 + 16); char* cur = (char*)s + 16;',
 'Se* s = m_0[i]; char* cur = (char*)(s + 1); char* end = (char*)s + (16 + s->m_0);']),
 ('(void*)(n + (u32)cur)',['cur + n']),
 ('const int a = fn_00cd9adc(m_8 * 4); c.ac(3, "SectorPtrs", m_0, m_4 * 4, a);',['const int a = fn_00cd9adc(m_8 * 4); c.ac(3, "SectorPtrs", m_0, m_4 * sizeof(Se*), a);','c.ac(3, "SectorPtrs", m_0, m_4 * sizeof(Se*), fn_00cd9adc(m_8 * 4));'])])
