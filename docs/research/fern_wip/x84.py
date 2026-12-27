from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00c86b80').read()
m=re.search(r'(const )?int p = .*?; (?=fn_|const int e)|int p; if .*?p = x\[0\]; |int p = x\[i\]; if .*?; ',s).group(0); print(m)
R('00c86b80',[(m,['const int p = i ? x[i] - x[i - 1] - al : x[0]; ','const int p = i ? *(x.m_data + i) - x[i - 1] - al : x[0]; ','const int p = i ? x.m_data[i] - x.m_data[i - 1] - al : x[0]; ','const int p = i ? *(int*)((char*)x.m_data + i * 4) - x[i - 1] - al : x[0]; ','const int p = i ? *(int*)((u32)x.m_data + i * 4) - x[i - 1] - al : x[0]; ','const int p = i ? *(int*)((u32)(i * 4) + (u32)x.m_data) - x[i - 1] - al : x[0]; ','const int* xp = x.m_data; const int p = i ? xp[i] - xp[i - 1] - al : xp[0]; ']),
 ('d + di, s + si, p',['di + d, s + si, p','d + di, si + s, p','&d[di], &s[si], p','(char*)((u32)d + di), s + si, p','d + di, (const char*)((u32)s + si), p'])],show=400)
s=open(K%'00d89030').read()
co=re.search(r'struct Co \{.*?\};',s).group(0)
bd=re.search(r'o\.cl\(1\);.*?hkBool r = m\.q\([^;]*;|Co c; o\.cl\(1\);.*?hkBool r = m\.q\([^;]*;',s).group(0)
A='struct Ar { u32 d; int n, c; Ar(u32 p, int k, int q) : d(p), n(k), c(q) {} }; '
N=[co]
C2=[A+'struct Co { u32 z[4]; %s m_16; Ar m_32; u32 y[5]; Co(const hkV& i, u32 p, int n) : %sm_32(p, n, n) {%s} };'%(t,a,b) for t,a,b in (('hkV','m_16(i), ',''),('hkV','',' m_16 = i; '),('hkW','','m_16 = i;'))]
C2=['struct hkW { V4 q; void operator=(const hkV& v) { q = v.q; } }; '+c for c in C2]
B=[]
for x in ('o.cl(1); Co c(m_32, m_24, m_28); Ma m;','o.cl(1); Ma m; Co c(m_32, m_24, m_28);','Co c(m_32, m_24, m_28); Ma m; o.cl(1);','Co c(m_32, m_24, m_28); o.cl(1); Ma m;'):
  for y in ('hkBool','bool'): B.append(x+' %s r = m.q(static_cast<const Fb*>(m_52), &c, i, o);'%y)
R('00d89030',[(co,C2),(bd,B),('m_64 = 0; m_68 = 0;',['m_68 = 0; m_64 = 0;'])],show=1200)
