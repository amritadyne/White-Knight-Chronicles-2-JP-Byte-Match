from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00e7a508.cpp').read()
m=re.search(r'const int a = fn_00cd9adc\((.*?)\); c\.ac\(3, "SectorPtrs", (.*?), a\);',s); print(m.group(0))
n=m.group(1)
sw=re.search(r'\{ int n; .*?break; \}',s).group(0)
k=lambda o,x: 'const Di::R& r = in.d->m_t[%s->m_1]; if (r.m_12) r.m_12(%s, cur + %s, in, c); cur += %s->m_3;'%(o,o,x,o)
R('00e7a508',[(m.group(0),['const int a = fn_00cd9adc(%s); const void* q = m_0; c.ac(3, "SectorPtrs", q, m_4 * 4, a);'%n,'const int a = fn_00cd9adc(%s); Co* k = &c; Se** q = m_0; const int u = m_4 * 4; k->ac(3, "SectorPtrs", q, u, a);'%n,'const int a = fn_00cd9adc(%s); const int u = m_4 * 4; const void* q = m_0; c.ac(3, "SectorPtrs", q, u, a);'%n]),
 (sw,['{ int n; case 4: case 5: case 12: case 13: n = 32; goto L; case 2: case 3: case 6: case 10: case 11: case 14: n = 16; L: { Fs fn = in.d->m_t[e->m_1].m_12; if (fn) fn(e, cur + n, in, c); } cur += e->m_3; break; }',
 '{ int n; case 4: case 5: case 12: case 13: n = 32; goto L; case 2: case 3: case 6: case 10: case 11: case 14: n = 16; L: { Fs fn = in.d->m_t[e->m_1].m_12; if (fn) fn(e, n + cur, in, c); } cur += e->m_3; break; }',
 'case 4: case 5: case 12: case 13: case 2: case 3: case 6: case 10: case 11: case 14: { int n = 16; if (e->m_0 == 4 || e->m_0 == 5 || e->m_0 == 12 || e->m_0 == 13) n = 32; '+k('e','n')+' break; }'])])
