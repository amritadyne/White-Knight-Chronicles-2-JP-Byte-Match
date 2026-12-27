from rr3 import *
import itertools
z=open(S+'/u2/last_00a4ac80.cpp').read(); H=z[:z.index('static inline bool ok')]+'extern "C" void fn_00a40114(u8*, u8);\n'
NR='if (%s) return 2; u32 e = stub_00a4a400(); if (!e) { BODY e = r; } return (u32)e;'; NE='u32 e = 2; if (!(%s)) { e = stub_00a4a400(); if (!e) { BODY e = r; } } return (u32)e;'; N2='if (%s) return 2; u32 e = stub_00a4a400(); if (e) return e; BODY return r;'
if 1:
 V=[]
 for R in ('u32','u64'):
  for sg in ('u32 h, u32 w, u32 q, Ms* m, int t','u32 h, int w, u32 q, Ms* m, int t'):
   for K in ('int k = t ? 50 : 2; if (w != 65534) { k = 11; if (w != 65535) k = t ? 51 : 3; }','int k; if (w == 65534) k = t ? 50 : 2; else if (w == 65535) k = 11; else k = t ? 51 : 3;','int k; switch (w) { case 65534: k = t ? 50 : 2; break; case 65535: k = 11; break; default: k = t ? 51 : 3; }'):
    for chk in (NR,NE,N2):
     b='u32 r = 2; Cm* c = (Cm*)stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u32 x = c->m_168(c, q); %s r = c->m_152((void*)x, k, w, m, q); } } stub_00a4a448();'%K
     V.append(H+'struct Ms { u32 z[16]; u32 tot; };\n%s f(%s) { %s }\n// as ._Z1fj%sjP2Msi 00a4bd8c\n'%(R,sg,(chk%'!m || m->tot > 1400').replace('BODY',b),'j' if 'u32 w' in sg else 'i'))
 go2('00a4bd8c',V,['-O2'],'u2',900)
for a,T in (('00a4b704','t ? 54 : 53'),('00a4ba44','t ? 52 : 4')):
 V=[]
 for push in ('if (cnt <= 7) { s[cnt].p = p; s[cnt].n = n; cnt++; tot += n; }','if (cnt <= 7) { s[cnt].p = p; s[cnt].n = n; tot += n; cnt++; }'):
  for pop in ('cnt--; tot -= s[cnt].n;','tot -= s[--cnt].n;'):
   for chk in (NR,NE):
    for lb in ('u32 n = (e2 - s) / 8 + 1; u32 x = c->m_168(c, u);','u8 n = (e2 - s) / 8 + 1; u32 x = c->m_168(c, u);','u32 x = c->m_168(c, u); u32 n = (e2 - s) / 8 + 1;'):
     for pn in ('m->push(q, (u8)n); m->push(b, l);',):
      b='u32 r = 2; Cm* c = (Cm*)stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[3]; int l; %s if (s) { fn_00a40114(b, n | 128); fn_00a401b4(b + 1, s); l = 3; } else { fn_00a40114(b, n); l = 1; } %s r = c->m_152((void*)x, %s, 0xffff, m, u); m->pop(); m->pop(); } } stub_00a4a448();'%(lb,pn,T)
      V.append(H+'struct Sg { const void* p; u32 n; }; struct Ms { Sg s[8]; u32 tot; int cnt; void push(const void* p, u32 n) { %s } void pop() { %s } };\nu32 f(u32 h, u32 s, u32 e2, const void* q, u32 u, Ms* m, int t) { %s }\n// as ._Z1fjjjPKvjP2Msi %s\n'%(push,pop,(chk%'!m || m->tot > 1400 || !q || s > e2').replace('BODY',b),a))
 go2(a,V,['-O2'],'u2',900)
