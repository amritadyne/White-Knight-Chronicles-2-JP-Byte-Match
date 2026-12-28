from iq2 import *
b=J[2][0]
sv='void ssv(int k, const T& v) { rv(k); for (int i = n; i < k; i++) d[i] = v; n = k; }'; assert sv in b
SV=['void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }','void ssv(int k, T v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }','void ssv(int k, const T& v) { const int o = n; if (o < k) { rv(k); T* p = d; for (int i = o; i < k; i++) p[i] = v; } n = k; }']
B0='template <class T> struct Ar : AB {'
W=[]
for i,x in enumerate(SV):
  y=b.replace(sv,x); W.append((y,(i,'a')))
  y2=y.replace(E,E.replace('const int w = m_0->m_20; ','').replace('ssv(w','ssv(m_0->m_20')); W.append((y2,(i,'b')))
  for q in (y,y2):
    # one zero-fill/init base
    W.append((q.replace(': m_0(c) {',': m_0(c), m_4(), m_10(), m_1c(), m_2c() {'),(i,'init')))
    W.append((q.replace('m_10.ss(n); m_4.ss(n); m_1c.ss(n);','m_10.ss(n); m_4.ss(n); m_1c.ss(n); const Cin* const C = m_0;').replace('else {','else { '),(i,'C')))
ev(W,out='hp/iq3',top=5); show(open(S+'/hp/iq3.cpp').read(),w=170); raw(open(S+'/hp/iq3.cpp').read(),n=0,m=50)
