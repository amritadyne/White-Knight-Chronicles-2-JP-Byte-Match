from ia1 import *
b=sw2(sw).replace('const int k = m_20.n; m_20.ss(k + c); u16* d = &m_20[k];','u16* d = m_20.xb(c);').replace('const int k = m_32.n; m_32.ss(k + c); u32* d = &m_32[k];','u32* d = m_32.xb(c);').replace('  void pb(const','  T* xb(int k) { const int o = n; ss(o + k); return d + o; }\n  void pb(const')
b0=sw.replace('const int k = m_20.n; m_20.ss(k + c); u16* d = &m_20[k];','u16* d = m_20.xb(c);').replace('const int k = m_32.n; m_32.ss(k + c); u32* d = &m_32[k];','u32* d = m_32.xb(c);').replace('  void pb(const','  T* xb(int k) { const int o = n; ss(o + k); return d + o; }\n  void pb(const')
ob='const int c = cn(s.m_8, s.m_12); '
V=[('m44',('{ m_44 = 0; int a','{ int a'),(': m_44(0) {',': m_44(0) {')) if 0 else ('in',('Mt::Mt(const Pt* p, int n) { m_44 = 0;','Mt::Mt(const Pt* p, int n) : m_44(0) {'))]
for n,a,z in (('cp','cpm(d, s.m_20, c * 2); e.m_20 = d;','e.m_20 = d; cpm(d, s.m_20, c * 2);'),('ei','const Pt& s = p[i]; Pt& e = m_8[i];','Pt& e = m_8[i]; const Pt& s = p[i];'),('dd','m_8.ss(n);','m_8.ss(n);  ')): V.append((n,(a,z)))
if __name__=='__main__':
  init('00d74f50',b); J=[]
  for nn,x in (('b',b),('b0',b0)):
    J.append((x,nn))
    for v in V:
      try: J.append((rp(*v[1:])(x),nn+v[0]))
      except KeyError: print('k',v[0])
    for a in perms(): J.append((rp(a[1])(x),nn+a[0]))
  ev(J,out='hp/ia1',top=8); s=open(S+'/hp/ia1.cpp').read(); show(s,w=190); raw(s,n=0,m=40)
