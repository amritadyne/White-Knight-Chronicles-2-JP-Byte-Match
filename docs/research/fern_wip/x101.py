from alt2 import R
import re,os
S=os.environ['S']; t=open(S+'/keep/hj_00cbb118.cpp').read()
f=re.search(r'static inline bool ip.*?\n',t).group(0); g=re.search(r'void f\(.*',t).group(0)
sw=re.search(r'switch \(m\.m_12\) \{ (.*?) break; case 25',f).group(1)
def G(k,ret,tail,ty): return 'void f(void* a, const Cl& c, char* p, int n, Cb* x) { if (n == 0) return; '+k+' do { const int m = k->nd(); for (int i = 0; i < m; i++) { const Mb& b = k->dm(i); if (b.m_16 & 0x200) continue; switch ('+ty+'b.m_12) { '+sw+' break; case 25: if (!pod(*b.sc())) goto no; break; default: goto no; } } k = k->gp(); } while (k); return; no: '+tail+' }'
T=['char* q = p; const int s = c.os(); if (c.hv()) { for (int i = 0; i < n; i++) { x->ap(a, q, 1); q += s; } } else { for (int i = 0; i < n; i++) { x->av(c, a, q, 1); q += s; } }','const int s = c.os(); char* q = p; if (c.hv()) { for (int i = 0; i < n; i++) x->ap(a, q + i * s, 1); } else { for (int i = 0; i < n; i++) x->av(c, a, q + i * s, 1); }','const int s = c.os(); if (c.hv()) { for (int i = 0; i < n; i++) x->ap(a, p + i * s, 1); } else { for (int i = 0; i < n; i++) x->av(c, a, p + i * s, 1); }']
V=[G(k,0,x,ty) for k in ['const Cl* k = &c;','const Cl& r = c; const Cl* k = &r;'] for x in T for ty in ['','(int)']]
t2=t.replace(g,'@@G'); open(S+'/keep/hj_00cbb118.cpp','w').write(t)
R('00cbb118',[(g,V),('u8 m_12;',['s8 m_12;','unsigned char m_12;'])],show=1500)
