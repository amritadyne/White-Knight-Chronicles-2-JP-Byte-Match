import re,os
src=open(os.environ['S']+'/hy13.py').read(); src=src[:src.index("J=[(rp((al,a),(cur[0],g),(AD,ad))")]; exec(src)
I='void ins(K k, u32 v) { i_((u32)k, v); }'; SG0='void i_(u32 k, u32 v) __asm__'
b=rp((I,'void ins(K k, int v) { i_((unsigned long)k, v); }'),(SG0,'void i_(unsigned long k, unsigned long v) __asm__'),(cur[0],'m_0[i].st(e, f);'))(b)
EX=['ex','ex2','ex3','ex4','e5','e6','e7','e8','e9']
b=b.replace('  T& ex() {','''  void e5() { ss5(n + 1); } void ss5(int k) { if (cap() < k) rm(sizeof(T)); n = k; } int e6() { if (cap() == n) rm(sizeof(T)); return n++; } int e7() { const int k = n; if (cap() == k) rm(sizeof(T)); n = n + 1; return k; }
  T* e8() { if (cap() == n) rm(sizeof(T)); T* p = d + n; n++; return p; } void e9() { if (cap() == n) rm(sizeof(T)); const int z = n; n = z + 1; }
  T& ex() {''',1)
A_=['if (m_24 == -1) { m_0.%s(); return m_0.n - 1; } const int k = m_24; m_24 = m_0[k].nx; return k;','if (m_24 == -1) { return m_0.%s(); } const int k = m_24; m_24 = m_0[k].nx; return k;','int k; if (m_24 == -1) { k = m_0.%s(); } else { k = m_24; m_24 = m_0[k].nx; } return k;','int k; if (m_24 == -1) { k = m_0.%s() - m_0.d; } else { k = m_24; m_24 = m_0[k].nx; } return k;','int k; if (m_24 == -1) { k = m_0.n; m_0.%s(); } else { k = m_24; m_24 = m_0[k].nx; } return k;','int k = m_24; if (k == -1) { k = m_0.n; m_0.%s(); } else m_24 = m_0[k].nx; return k;','int k = m_24; if (k == -1) { k = m_0.n; m_0.%s(); return k; } m_24 = m_0[k].nx; return k;']
J=[(b.replace(al,'int al() { %s }'%(a%e)),(i,e)) for i,a in enumerate(A_) for e in EX]
J+=[(s.replace('m_24 == -1','m_24 < 0').replace('k == -1','k < 0'),n+('lt',)) for s,n in J]
ev(J,out='hp/hy14',top=12); q=open(S+'/hp/hy14.cpp').read(); show(q)
