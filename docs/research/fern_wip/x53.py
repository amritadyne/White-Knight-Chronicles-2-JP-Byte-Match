from alt2 import R
import re,itertools
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00c8fc00').read()
a='h->m_12 = q - (char*)p; h->m_0 = 0x2345656; h->m_4 = s; h->m_8 = cl;'
T=a.replace('; ',';|').split('|')
print(s[s.index('void* Tm::aa(int a_'):][:900])
R('00c8fc00',[(a,[' '.join(p) for p in itertools.permutations(T)])])
