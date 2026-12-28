import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
import itertools,re
S='/tmp/claude-0/s/551377546439/scratchpad'
for a,sy,E in (('0102cd04','_ZN2BsItE8replacedEjjPKtj','u16'),('0104b044','_ZN2BsIcE8replacedEjjPKcj','char')):
  b=open(S+'/rep_%s.cpp'%a).read(); i=b.index('template <> ',b.rindex('::replaced(')-40); hd=b[:i]; f=b[i:]
  bodyi=f[f.index('{'):]; sig=f[:f.index('{')]
  R='if (inside(q)) return replace(o, n0, *this, q - my(), n);'; assert R in f
  K='u32 k;\n  if ((0 < n || 0 < n0) && grow(k = m_n + n - n0))'; assert K in f
  J=[(b,'0'),(hd+sig+'{ return replacei(o, n0, q, n); }\n','i')]
  for n,x in {'a':'if (inside(q)) { u32 ro = q - my(); return replace(o, n0, *this, ro, n); }','b':'if (inside(q)) { const Bs& s = *this; return replace(o, n0, s, q - my(), n); }','c':'if (inside(q)) { replace(o, n0, *this, q - my(), n); return *this; }','d':'if (inside(q)) return replace(o, n0, *this, q - cstr(), n);','e':'if (inside(q)) return replace(o, n0, *this, (u32)(q - my()), n);','f':'if (inside(q)) return this->replace(o, n0, *(const Bs*)this, q - my(), n);'}.items(): J.append((b.replace(R,x),n))
  for n,x in {'x':'u32 k = m_n + n - n0;\n  if ((0 < n || 0 < n0) && grow(k))','y':'u32 k;\n  if (0 < n || 0 < n0) if (grow(k = m_n + n - n0))','z':'u32 k = m_n - n0 + n;\n  if ((0 < n || 0 < n0) && grow(k))','w':'u32 k;\n  if ((0 < n || 0 < n0) && grow(k = n + m_n - n0))'}.items(): J.append((b.replace(K,x),n))
  P=re.search(r'u32 m = m_n - n0 - o;\n    u32 ns = m_n \+ n - n0;\n    if \(m_n < ns\) grow\(ns\);',b).group(0)
  for n,x in {'1':'u32 ns = m_n + n - n0;\n    u32 m = m_n - n0 - o;\n    if (m_n < ns) grow(ns);','2':'u32 m = m_n - n0 - o, ns = m_n - n0 + n;\n if (m_n < ns) grow(ns);','3':'u32 m = m_n - n0 - o;\n    u32 ns = n + m_n - n0;\n    if (m_n < ns) grow(ns);'}.items(): J.append((b.replace(P,x),n))
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:20])
