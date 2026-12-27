from alt import *
s=src('00aa7eac'); a='int lo = g_01539b38_.m_12; int s = a + lo; int hi = g_01539b38_.m_16; if (s < lo || hi < s) goto er; int t = b + lo; if (t < lo || hi < t) goto er;'
G='g_01539b38_.'
L=['int lo = G m_12; int hi = G m_16; int s = a + lo; if (s < lo || hi < s) goto er; int t = b + lo; if (t < lo || hi < t) goto er;',
'int s = a + G m_12; if (s < G m_12 || G m_16 < s) goto er; int t = b + G m_12; if (t < G m_12 || G m_16 < t) goto er;',
'if (a + G m_12 < G m_12 || G m_16 < a + G m_12) goto er; if (b + G m_12 < G m_12 || G m_16 < b + G m_12) goto er; int s = a + G m_12, t = b + G m_12;',
'if (!in(a + G m_12) || !in(b + G m_12)) goto er; int s = a + G m_12, t = b + G m_12;',
'int s = a + G m_12; if (!in(s)) goto er; int t = b + G m_12; if (!in(t)) goto er;',
'int s = a + G m_12; if (!in2(s)) goto er; int t = b + G m_12; if (!in2(t)) goto er;',
'int s = a + G m_12; if (!in3(s, G m_12, G m_16)) goto er; int t = b + G m_12; if (!in3(t, G m_12, G m_16)) goto er;',
'int s = a + G m_12; if (G m_12 > s || G m_16 < s) goto er; int t = b + G m_12; if (G m_12 > t || G m_16 < t) goto er;']
I='static inline int in(int v) { return G m_12 <= v && v <= G m_16; }\nstatic inline int in2(int v) { if (v < G m_12) return 0; if (G m_16 < v) return 0; return 1; }\nstatic inline int in3(int v, int a, int b) { return a <= v && v <= b; }\nvoid f('
run('00aa7eac',[s.replace(a,x).replace('void f(',I).replace('G ',G) for x in L],500)
