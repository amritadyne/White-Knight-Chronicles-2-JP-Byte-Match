import os
s=open(os.environ['S']+'/u2/zq4.py').read(); s0=open(os.environ['S']+'/u2/zq1.py').read(); exec(s0[:s0.index("# 332d8")])
exec(s[s.index("# 4bd8c"):s.index("O=[]\nfor t in ('int','u32')")])
h=h.replace('(*m_168)(u32, u32)','(*m_168)(void*, u32)')
O=[]
for ck in ('static inline int ck(const Bf* q) { if (!q || q->m_64 > 1400) return 2; return stub_00a4a400(); }\n',):
 for sel in ('int t = b ? 50 : 2; if (p != 65534) { t = 11; if (p != 65535) t = b ? 51 : 3; }','int t = 2 + (b ? 48 : 0); if (p != 65534) { t = 11; if (p != 65535) t = (b ? 48 : 0) + 3; }','int t; if (p == 65534) t = b ? 50 : 2; else if (p == 65535) t = 11; else t = b ? 51 : 3;'):
  for v in ('int e = ck(q); if (e) return e; u32 r = 2; Cx* c = stub_00a4957c(h); if (c) { r = 0xcb2d; if (c->m_8 == 8) { u32 s = c->m_168(h, k); %s r = c->m_152(s, t, p, q, k); } } stub_00a4a448(); return r;',
   'if (!q || q->m_64 > 1400) return 2; { int e = stub_00a4a400(); if (e) return e; } int r = 2; Cx* c = stub_00a4957c(h); if (c) { r = 0xcb2d; if (c->m_8 == 8) { u32 s = c->m_168(h, k); %s r = c->m_152(s, t, p, q, k); } } stub_00a4a448(); return r;',
   'int e; if (!q || q->m_64 > 1400) e = 2; else e = stub_00a4a400(); if (e) return e; u32 r = 2; Cx* c = stub_00a4957c(h); if (c) { r = 0xcb2d; if (c->m_8 == 8) { u32 s = c->m_168(h, k); %s r = c->m_152(s, t, p, q, k); } } stub_00a4a448(); return r;'):
   for th in ('h','x'):
    vv=v if th=='h' else v.replace('c->m_168(h, k)','c->m_168(k)').replace('u32 s','u32 s')
    hx=h if th=='h' else h.replace('(*m_168)(void*, u32)','(*m_168)(u32)')
    O.append((hx+ck,vv%sel))
A('00a4bd8c','void* h, int p, u32 k, const Bf* q, int b','PvijPK2Bfi',O,'u32',1600)
