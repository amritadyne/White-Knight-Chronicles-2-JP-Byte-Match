import os
s=open(os.environ['S']+'/u2/zq1.py').read(); exec(s[:s.index("# 332d8")].replace("E=U(","E=U("))
FT='extern "C" { extern %s; }\n'
# a4a29c
O=[]
for gl in ('extern "C" { extern St g_015348e4_; }\n','extern "C" St g_015348e4_ = {0};\n'):
 for ct in ('void*','char*'):
  for al in ('u32 stub_00a40024(void**, u32)',):
   h='struct St { char z[140]; u32* m_140; u32 m_144; };\n'+gl+stub('int','stub_00a40024','void*, u32')+stub('void','stub_00a3fc2c','void**')+'extern "C" void* memcpy(void*, const void*, u32);\nstatic inline int al(void* o, u32 n) { *(void**)o = 0; return stub_00a40024((void*)((u32)o & ~15u), n); }\n'
   for t1 in ('void* q = 0; u32* p = 0;','u32* p = 0; void* q = 0;'):
    for lp in ('if (g_015348e4_.m_140[i] == 0) goto found;',):
     O.append((h,'''*o = 0; %s u32 n = g_015348e4_.m_144; u32 i; u32 k = 10;
if (n) { u32* t = g_015348e4_.m_140; for (i = 0; i < n; i++) if (t[i] == 0) goto found; k = i + 10; }
{ p = 0; int r = stub_00a40024(&p, k * 4 & ~3); if (r) return r; if (g_015348e4_.m_140) { memcpy(p, g_015348e4_.m_140, g_015348e4_.m_144 * 4); stub_00a3fc2c((void**)&g_015348e4_.m_140); } i = n; g_015348e4_.m_144 = k; g_015348e4_.m_140 = p; }
found: { int r = stub_00a40024(&q, 180); if (r) return r; g_015348e4_.m_140[i] = (u32)q; *o = i; } return 0;'''%t1))
O=[(a.replace('int stub_00a40024','int stub_00a40024'),b) for a,b in O]
A('00a4a29c','u32* o','Pj',O,'u32',900)
# 390d4
h='struct Ms { u32 m_0; u32 m_4; u32 m_8; u32 m_12; u32 m_16; u32 m_20; int m_24; }; struct Hd { u32 a, b, c; }; struct Cb { char z[60]; void (*m_60)(Ms*); u32 m_64; char y[40]; void (*m_108)(Ms*); u32 m_112; }; extern "C" { extern Cb g_01533e18_; }\n'
h+='static inline void ini(Ms* m) { %s }\n'
O=[]
Z1='m->m_0 = 0; m->m_4 = 0; m->m_24 = 0; m->m_8 = 0; m->m_12 = 0; m->m_16 = 0; m->m_20 = 0;'
Z2='m->m_0 = 0; m->m_4 = 0; m->m_8 = 0; m->m_12 = 0; m->m_16 = 0; m->m_20 = 0; m->m_24 = 0;'
for z in (Z1,Z2,'__builtin_memset(m, 0, 28);'):
 for cp in (' '.join('((u8*)&d)[%d] = p[%d];'%(i,i) for i in range(12)),'__builtin_memcpy(&d, p, 12);','for (int i = 0; i < 12; i++) ((u8*)&d)[i] = p[i];'):
  for sw in ('switch (k) { case 0: break; case 1: { %s } }','if (k > 1) return; if (k != 1) return; %s','if (k <= 1) { Ms m; if (k == 1) { %s } }'):
   for dd in ('Hd d; Ms m;','Ms m; Hd d;'):
    bd='%s ini(&m); %s m.m_0 = a; m.m_4 = b; m.m_12 = d.a; m.m_8 = d.b; m.m_16 = d.c; if (g_01533e18_.m_60) { m.m_24 = g_01533e18_.m_64; g_01533e18_.m_60(&m); } if (g_01533e18_.m_108) { m.m_24 = g_01533e18_.m_112; g_01533e18_.m_108(&m); }'%(dd,cp)
    O.append((h%z,sw%bd))
A('00a390d4','u32 a, u32 b, const u8* p, u32 k','jjPKhj',O[:24],'void',900)
A('00a390d4','u32 a, u32 b, const u8* p, u32 k','jjPKhj',O[24:],'void',900)
# 4bd8c
h='struct Bf { char z[64]; u32 m_64; }; struct Cx { char y[8]; int m_8; char z[140]; u32 (*m_152)(u32, int, int, const Bf*, u32); char x[12]; u32 (*m_168)(u32, u32); };\n'+stub('int','stub_00a4a400','')+stub('Cx*','stub_00a4957c','void*')+stub('void','stub_00a4a448','')
O=[]
for t in ('int','u32'):
 for sel in ('int t; if (p == 65534) t = b ? 50 : 2; else if (p == 65535) t = 11; else t = b ? 51 : 3;','int t; if (p == 65534) t = b != 0 ? 50 : 2; else { t = 11; if (p != 65535) t = b != 0 ? 51 : 3; }'):
  for v in ('if (!q || q->m_64 > 1400) return 2; int e = stub_00a4a400(); if (e) return e; u32 r = 2; Cx* c = stub_00a4957c(h); if (c) { r = 0xcb2d; if (c->m_8 == 8) { u32 s = c->m_168(h2, k); %s r = c->m_152(s, t, p, q, k); } } stub_00a4a448(); return r;',):
   for dcl in ('0xcb2d',):
    v2=v.replace('c->m_168(h2, k)','c->m_168(stub_x, k)')
    O.append((h.replace('(*m_168)(u32, u32)','(*m_168)(Cx*, u32)'),v.replace('c->m_168(h2, k)','c->m_168(c, k)')%sel))
    O.append((h.replace('(*m_168)(u32, u32)','(*m_168)(Cx*, u32)').replace('u32 (*m_152)(u32, int, int,','u32 (*m_152)(u32, int, u32,'),v.replace('c->m_168(h2, k)','c->m_168(c, k)')%sel))
A('00a4bd8c','void* h, int p, u32 k, const Bf* q, int b','PvijPK2Bfi',O,'u32',900)
