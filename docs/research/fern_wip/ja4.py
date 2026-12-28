from ja1 import *
s=open(S+'/hp/ja3.cpp').read(); init('00fc5e80',s)
sv=re.search(r'  void ssv\(int k, const T& v\) \{.*?\n',s).group(0); rv=re.search(r'  void rv\(int k\) \{.*?\n',s).group(0); print(sv,rv)
SV=[sv,'  void ssv(int k, const T& v) { const int o = n; if (k <= o) { n = k; return; } rv(k); for (int i = o; i < k; i++) d[i] = v; n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (o < k) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }\n','  void ssv(int k, T v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); int i = o; do { d[i] = v; } while (++i < k); } n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (k > o) { if (cap() < k) { int c2 = 2 * cap(); rsf(this, k < c2 ? c2 : k, sizeof(T)); } for (int i = o; i < k; i++) d[i] = v; } n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (__builtin_expect(k > o, 0)) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }\n','  void ssv(int k, const T& v) { for (int i = n; i < k; i++) { if (i == n) rv(k); d[i] = v; } n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (k > o) { ss(k); for (int i = o; i < k; i++) d[i] = v; } else n = k; }\n','  void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; n = k; } else n = k; }\n']
RV=[rv,'  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; if (k >= c2) c2 = k; rsf(this, c2, sizeof(T)); } }\n','  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; int q = k; if (k < c2) q = c2; rsf(this, q, sizeof(T)); } }\n','  void rv(int k) { if (cap() >= k) return; int c2 = 2 * cap(); rsf(this, k < c2 ? c2 : k, sizeof(T)); }\n']
J=[]
for a,x in enumerate(SV):
  for b,y in enumerate(RV):
    J.append((s.replace(sv,x).replace(rv,y),(a,b)))
ev(J,out='hp/ja4',top=8); r=open(S+'/hp/ja4.cpp').read(); show(r,w=170); raw(r,n=0,m=20)
