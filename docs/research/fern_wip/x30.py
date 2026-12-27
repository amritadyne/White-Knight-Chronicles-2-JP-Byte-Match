from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00e375e8.cpp').read()
a='Is* x = a->m_200; Is* y = b->m_200; Is* s; if (x == y) { '
i=s.index(a); j=s.index('else {',i); T=s[i:j+6]; U=s[j+6:s.index('Cb* z = m.m_8',j)]
Uw=re.sub(r'\bx\b','s',U).replace('s = y;','s = y;')
ab=re.search(r'Bo\* b = gb\(m.m_20\); Bo\* a = gb\(m.m_16\);|const Cl\* cb.*?gb\(ca\);',s).group(0)
print(U)
n='Is* s = a->m_200; Is* y = b->m_200; if (s == y) { s->m_f = 1; } else if (a->m_232 == 5) s = y; else if (b->m_232 == 5) { } else {'
n2='Is* y = b->m_200; Is* s = a->m_200; if (s == y) { s->m_f = 1; } else if (a->m_232 == 5) s = y; else if (b->m_232 != 5) {'
R('00e375e8',[(T+U,[T+U.replace('if (k == q) y = x;','if (k == q) y = x; '),n+Uw,n2+Uw,T.replace('Is* x = a->m_200; Is* y = b->m_200;','Is* y = b->m_200; Is* x = a->m_200;')+U]),
 (re.search(r'const char\* p = a\.d\[i\];.*?return true;',s).group(0),['char* p = a.d[i]; if (!(p > m) && p + 512 > m) return true;','char* p = a.d[i]; if (p > m || p + 512 <= m) continue; return true;']),
 ('i < a.n; i++',['i < s->m_92.n; i++']),
 ('else if (a->m_232 == 5)','else if (a->m_232 == 5)') if 0 else (ab,['Cl* const* pr = &m.m_16; Bo* b = gb(pr[1]); Bo* a = gb(pr[0]);'])])
