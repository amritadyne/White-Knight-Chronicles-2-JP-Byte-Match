from rr3 import *
z=open(S+'/u2/last_00a4ac80.cpp').read(); V=[]
o='if (c && q && c->m_120) r = c->m_176(c, (u32)q);'; assert o in z
for n in ('Cm* d = c; if (c && q && d->m_120) r = d->m_176(c, (u32)q);','if (c && q) { Cm* d = c; if (d->m_120) r = d->m_176(d, (u32)q); }','if (q && c && c->m_120) r = c->m_176(c, (u32)q);','if (c != 0 && q != 0 && c->m_120 != 0) r = (*c->m_176)(c, (u32)q);','if (!c || !q) ; else if (c->m_120) r = c->m_176(c, (u32)q);','if (c) if (q) if (c->m_120) r = c->m_176(c, (u32)q);','const Cm* k = c; if (c && q && k->m_120) r = k->m_176(c, (u32)q);','volatile Cm* k = c; if (c && q && k->m_120) r = k->m_176(c, (u32)q);','u32 k = (u32)c; if (c && q && ((Cm*)k)->m_120) r = ((Cm*)k)->m_176(c, (u32)q);','u32 k = (u32)c; if (k && q && ((Cm*)k)->m_120) r = ((Cm*)k)->m_176((void*)k, (u32)q);','if (c && q && ok(c)) r = c->m_176(c, (u32)q);'):
  V.append(z.replace(o,n).replace('u32 f(u32 h,','static inline bool ok(Cm* c) { return c->m_120 != 0; }\nu32 f(u32 h,'))
go2('00a4ac80',V,['-O2'],'u2',300)
H=z[:z.index('u32 f(u32 h')]; V=[]
for R in ('u32','u64'):
 for sg in ('u32 h, u32 w, u32 q, Ms* m, int t','u32 h, int w, u32 q, Ms* m, int t'):
  for ab in ('(t ? 64 : 0)','(t != 0 ? 64 : 0)','((t != 0) << 6)'):
   for K in ('int k = T | 2; if (w != 65534) { k = 11; if (w != 65535) k = T | 3; }','int k; if (w == 65534) k = T + 2; else if (w == 65535) k = 11; else k = T + 3;','int k; switch (w) { case 65534: k = T | 2; break; case 65535: k = 11; break; default: k = T | 3; }'):
    for chk in ('if (!m || m->tot > 1400) return 2; u32 e = stub_00a4a400(); if (!e) { BODY e = r; } return (u32)e;','u32 e = 2; if (m && m->tot <= 1400) { e = stub_00a4a400(); if (!e) { BODY e = r; } } return (u32)e;'):
     H2=H.replace('u32 (*m_168)(void*, u32);','u32 (*m_168)(void*, u32);').replace('u32 (*m_152)(void*, u32, u32, void*, u32);','u32 (*m_152)(void*, u32, u32, void*, u32);')
     b='u32 r = 2; Cm* c = (Cm*)stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u32 x = c->m_168(c, q); %s r = c->m_152((void*)x, k, w, m, q); } } stub_00a4a448();'%K.replace('T',ab)
     V.append(H2+'struct Ms { u32 z[16]; u32 tot; };\n%s f(%s) { %s }\n// as ._Z1fj%sjP2Msi 00a4bd8c\n'%(R,sg,chk.replace('BODY',b),'j' if 'u32 w' in sg else 'i'))
go2('00a4bd8c',V,['-O2'],'u2',900)
