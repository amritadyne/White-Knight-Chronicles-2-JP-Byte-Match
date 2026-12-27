import os
s=open(os.environ['S']+'/u2/zq4.py').read(); s0=open(os.environ['S']+'/u2/zq1.py').read(); exec(s0[:s0.index("# 332d8")])
exec(s[s.index("# 4bd8c"):s.index("O=[]\nfor t in ('int','u32')")])
h=h.replace('(*m_168)(u32, u32)','(*m_168)(void*, u32)').replace('(*m_152)(u32, int, int,','(*m_152)(u32, u32, u32,')
O=[]
sels=('int t = b ? 50 : 2; if (p != 65534) { t = 11; if (p != 65535) t = b ? 51 : 3; }','int t = 2 + (b ? 48 : 0); if (p != 65534) { t = 11; if (p != 65535) t = (b ? 48 : 0) + 3; }','int t; if (p == 65534) t = b ? 50 : 2; else if (p == 65535) t = 11; else t = b ? 51 : 3;','int t; switch (p) { case 65534: t = b ? 50 : 2; break; case 65535: t = 11; break; default: t = b ? 51 : 3; }','int t = g(p, b);')
h+='static inline int g(int p, int b) { if (p == 65534) return b ? 50 : 2; if (p == 65535) return 11; return b ? 51 : 3; }\n'
B='u32 r = 2; Cx* c = stub_00a4957c(h); if (c) { r = 0xcb2d; if (c->m_8 == 8) { u32 s = c->m_168(c, k); %s r = c->m_152(s, t, p, q, k); } } stub_00a4a448(); return r;'
IN='static inline u32 in(void* h, int p, u32 k, const Bf* q, int b) { %s }\n'
for sel in sels:
 O.append((h,'if (!q || q->m_64 > 1400) return 2; { u32 e = stub_00a4a400(); if (e) return e; } '+B%sel))
 O.append((h,'u32 e; if (!q || q->m_64 > 1400) { e = 2; return e; } e = stub_00a4a400(); if (e) return e; '+(B%sel).replace('return r;','e = r; return e;')))
 O.append((h+IN%(B%sel),'if (!q || q->m_64 > 1400) return 2; u32 e = stub_00a4a400(); if (e) return e; return in(h, p, k, q, b);'))
 O.append((h+IN%('if (stub_00a4a400_) return 2;'.replace('if (stub_00a4a400_) return 2;','')+B%sel),'u32 e; if (!q || q->m_64 > 1400) e = 2; else { e = stub_00a4a400(); if (!e) e = in(h, p, k, q, b); } return e;'))
A('00a4bd8c','void* h, int p, u32 k, const Bf* q, int b','PvijPK2Bfi',O,'u32',1300)
