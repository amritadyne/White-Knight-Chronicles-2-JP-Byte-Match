from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00d7fcc0.cpp').read()
m=re.search(r'const Pt t = a\[i\]; a\[i\] = a\[j\]; a\[j\] = t;',s); assert m
n=re.search(r'(int h = m_16.*?\}|if \(m_16.n > 1\) \{.*?\}|Ar& r = m_16;.*?\})',s).group(1); print(n)
R('00d7fcc0',[(m.group(0),['const Pt t = a[j]; a[j] = a[i]; a[i] = t;']),(n,['Ar& r = m_16; Pt* d = r.d; if (r.n > 1) { Cm c; qr(d, 0, r.n - 1, c); }','Ar& r = m_16; Pt* d = r.d; const int n = r.n; if (n > 1) { Cm c; qr(d, 0, n - 1, c); }']),('int i = l, j = h;',['int j = h, i = l;','int j = h; int i = l;'])])
