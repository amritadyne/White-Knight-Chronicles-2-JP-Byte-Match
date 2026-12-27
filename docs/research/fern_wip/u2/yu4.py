from alt import *
s=src('00ab5204')
P1='if (d && n > 0) { *d++ = *s++; n--; }'
P2='if (d) { if (n > 0) { *d++ = *s++; n--; } }'
P3='if (d != 0 && 0 < n) { *d = *s; d++; s++; n--; }'
V=[]
for a in ('s += 2;','const char* p = s + 1; s = p + 1;','s++; s++;'):
  for b in (P1,P2,P3): V.append(s.replace('s += 2;',a).replace(P1,b))
V.append(s.replace(' '.join([P1]*3),'for (int i = 0; i < 3; i++) '+P1)); V.append(s.replace(' '.join([P1]*3),'for (int i = 0; i < 3; i++) '+P1).replace('s += 2;','s++; s++;'))
print(s.count(P1)); run('00ab5204',V,500)
s=src('00ab1768'); V=[]
V=[re.sub(r'(int|s64) n = stub_00ab1598\(p\) - p->m_560;',x,s) for x in ('s64 n = stub_00ab1598(p) - p->m_560;',)]
V+=[s.replace('m_608 = d + p->m_560','m_608 = p->m_560 + d'),s.replace('volatile int m_616, m_620, m_624, m_628','volatile int m_616, m_620, m_624, m_628').replace('p->m_608 = d + p->m_560;','{ u32 a = d + p->m_560; p->m_608 = a; }')]
i=s.find('if (e)'); print(s[i-50:i+560])
run('00ab1768',V,500)
s=src('00ab2160'); i=s.find('for (int i'); print(s[i:i+260])
