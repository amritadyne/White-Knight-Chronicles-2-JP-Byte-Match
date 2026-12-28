from ja1 import *
s=open(S+'/hp/ja3.cpp').read(); init('00fc5e80',s)
sv=re.search(r'  void ssv\(int k, const T& v\) \{.*?\n',s).group(0)
i=s.index('  if (s->m_2c->m_10 != k)', s.index('Ob::Ob(')) if 'if (s->m_2c->m_10 != k)' in s else s.index('  if (k != ')
j=s.index('  m_18.m_0 = k'); b=s[i:j]
B=[b]
C1=re.search(r'\{ const int\* const v = s->m_20;.*?a?m_38\[j\] = r; \} \}|\{ const int\* const v = s->m_20;.*?\} \}',b).group(0)
FN='''static inline void f1(Ar<s16>& a, const Sk* s, int k) { a.ssv(k, -1); for (int i = 0; i < s->m_2c->m_10; i++) %s }
static inline void f2(Ar<s16>& a, const Sk* s, int k) { a.ssv(k, -1); for (int i = 0; i < s->m_2c->m_10; i++) a[i] = s->m_2c->m_4[i]; }
'''%C1.replace('m_38[','a[')
B.append('  if (s->m_2c->m_10 != k) f1(m_38, s, k); else f2(m_38, s, k);\n'); B.append('  if (s->m_2c->m_10 == k) f2(m_38, s, k); else f1(m_38, s, k);\n')
G=['  void ssv(int k, const T& v) { const int o = n; if (k > o) gr(o, k, v); n = k; } void gr(int o, int k, const T& v) { rv(k); for (int i = o; i < k; i++) d[i] = v; }\n','  void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); T* p = d; for (int i = o; i < k; i++) d[i] = v; } n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); fl(d + o, k - o, v); } n = k; } static void fl(T* p, int c, const T& v) { for (int i = 0; i < c; i++) p[i] = v; }\n','  void ssv(int k, const T& v) { int o = n; if (k > o) { rv(k); while (o < k) { d[o] = v; o++; } } n = k; }\n','  void ssv(int k, const T& v) { int o = n; if (k > o) { rv(k); do { d[o] = v; o++; } while (o < k); } n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (o >= k) { n = k; } else { rv(k); for (int i = o; i < k; i++) d[i] = v; n = k; } }\n','  void ssv(int k, const T& v) { const int o = n; const int m = k - o; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) (*this)[i] = v; } this->n = k; }\n']
J=[]
for a,x in enumerate([sv]+G):
  for c,y in enumerate(B): J.append((s.replace(sv,x).replace('Ob::Ob(',FN+'Ob::Ob(').replace(b,y),(a,c)))
# assert/trap free variants of map access
ev(J,out='hp/ja5',top=8)
x=s.replace(sv,'  void ssv(int k, const T& v) { const int o = n; if (k <= o) { n = k; return; } rv(k); for (int i = o; i < k; i++) d[i] = v; n = k; }\n'); show(x,w=260)
