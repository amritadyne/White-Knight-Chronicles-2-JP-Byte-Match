from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00f06068.cpp').read()
w=re.search(r'while \(s\.st\(\) != 3.*?\} (?=o\.m_16)',s).group(0)
g=lambda x: re.sub(r'\bs\.','g.',x).replace('g.nm','s.nm')
b='float x = r / 5.0f; '
assert b in s
up=re.search(r's\.ex\(x\); (.*?) \} $',w).group(1)
L=['while (g.st() != 3 || g.ds() < eps) { g.go(t, fl); g.ex(x); %s }','while (!(g.st() == 3 && g.ds() >= eps)) { g.go(t, fl); g.ex(x); %s }']
U=[g(up),'if (g.st() == 3) { x += x; g.rs(); } else x += x;','x += x; if (g.st() == 3) g.rs();']
out='o.m_16 = s.nm(); o.m_32 = s.rt(); o.m_0 = s.ds();'
assert out in s
R('00f06068',[('z[24]',['z[8]']),(b+w,[b+'Sx& g = s; '+l%u+' ' for l in L for u in U]),(out,['o.m_16 = g.nm(); o.m_32 = g.rt(); o.m_0 = g.ds();'])])
