exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
HD=hh('const void*','u32','u8*','struct Ty*')
O=[]
b='if (!q || !e || e <= s || e > 0xffff) return 2; u32 er = stub_00a4a400(); if (er) return er; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[3]; Ms m; %s u8 l = (e - s) / 8 + 1; if (s) { fn_00a40114(b, l | 128); fn_00a401b4(b + 1, s); n = 3; } else { fn_00a40114(b, l); n = 1; } m.a = q; m.b = l; m.c = b; m.d = n; m.tot = n + l; m.cnt = 2; r = c->m_152(c->m_120, 57, 0xffff, &m, 64); } } stub_00a4a448(); return r;'
A('00a4b480','u32 h, u32 s, u32 e, const void* q','jjjPKv',[(HD,b%n) for n in ('u32 n;','int n;')]+[(HD,(b%n).replace('u8 b[3]; Ms m;','Ms m; u8 b[3];')) for n in ('u32 n;',)],'u32',900)
b='u32 er = stub_00a4a400(); if (er) return er; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { u8 b[4]; Ms m; %s fn_00a40114(b, t); u8 l = (e - s) / 8 + 1; if (s) { fn_00a40114(b + 1, l | 128); fn_00a401b4(b + 2, s); n = 4; } else { fn_00a40114(b + 1, l); n = 2; } m.a = q; m.b = l; m.c = b; m.d = n; m.tot = n + l; m.cnt = 2; r = c->m_152(c->m_120, 41, 0xffff, &m, 64); } stub_00a4a448(); return r;'
for tt in ('u8','u32'):
 A('00a4a7c4','u32 h, u32 s, u32 e, const void* q, %s t'%tt,'jjjPKv%s'%('h' if tt=='u8' else 'j'),[(HD,b%n) for n in ('u32 n;','int n;')]+[(HD,(b%n).replace('u8 l = (e - s) / 8 + 1;','u32 l = (e - s) / 8 + 1;').replace('m.b = l;','m.b = (u8)l;').replace('+ l;','+ (u8)l;')) for n in ('u32 n;',)],'u32',900)
b='if (w - 4 > 2) return 52000; %s Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[4]; Ms m; u32 n; fn_00a40114(b, w); if (x) { fn_00a40114(b + 1, l | 128); fn_00a401b4(b + 2, x); n = 4; } else { fn_00a40114(b + 1, l); n = 2; } m.a = q; m.b = l; m.c = b; m.d = n; m.tot = n + l; m.cnt = 2; r = c->m_152(c->m_120, 47, 0xffff, &m, 64); } } stub_00a4a448(); return r;'%'u32 er = stub_00a4a400(); if (er) return er; u32 r = 2;'
for tt in ('u8','u32'): A('00a4a478','u32 h, u32 x, %s l, const void* q, u32 w'%tt,'jj%sPKvj'%('h' if tt=='u8' else 'j'),[(HD,b)],'u32',900)
# 528d8
h='struct Tt; struct Qk { u32 m_0; int m_4; int m_8; }; struct Tq { char z[12]; Qk* m_12; }; struct Cv { char z[120]; Tq* m_120; }; struct Gv { char z[32]; u32 (*m_32)(u32, int, int, int, void*, void*); char y[36]; u32 (*m_72)(u32, int, int, int, int, void*, int*); }; extern "C" { extern Gv* g_01531668_; }\n'+U('00a4957c','u32','Cv*')+U('00a5265c','Tq*','int')
O=[]
for n in ('u32 r = 2;',):
 O.append((h,'Cv* c = stub_00a4957c(h); if (c) { Tq* t = c->m_120; if (stub_00a5265c(t) == 1) { Qk* q = t->m_12; if (!q) return 3; if (!g_01531668_) return 7; u32 r = g_01531668_->m_32(q->m_0, q->m_8, 0, 0, a, x); if (r) return r; return g_01531668_->m_32(q->m_0, q->m_8, 1, 0, b, y); } } return 2;'))
 O.append((h,'Cv* c = stub_00a4957c(h); if (!c) return 2; Tq* t = c->m_120; if (stub_00a5265c(t) != 1) return 2; u32 r = 3; Qk* q = t->m_12; if (q) { r = 7; if (g_01531668_) { r = g_01531668_->m_32(q->m_0, q->m_8, 0, 0, a, x); if (r == 0) r = g_01531668_->m_32(q->m_0, q->m_8, 1, 0, b, y); } } return r;'))
 O.append((h,'Cv* c = stub_00a4957c(h); if (c) { Tq* t = c->m_120; if (stub_00a5265c(t) == 1) { u32 r = 3; Qk* q = t->m_12; if (q) { r = 7; if (g_01531668_) { r = g_01531668_->m_32(q->m_0, q->m_8, 0, 0, a, x); if (r) return r; r = g_01531668_->m_32(q->m_0, q->m_8, 1, 0, b, y); } } return r; } } return 2;'))
A('00a528d8','u32 h, void* a, void* b, void* x, void* y','jPvS_S_S_',O,'u32',900)
MS='struct Ms { const void* a; u32 b; u8* c; u32 d; char z[48]; int tot; int cnt; }; '
O=[]
for order in ('m.c = b; m.a = q; m.b = n; m.d = 3; m.tot = n + 3; m.cnt = 2;','m.a = q; m.b = n; m.c = b; m.d = 3; m.tot = n + 3; m.cnt = 2;'):
 for g in ('if (!g_01531668_) return 7;',):
  for v in ('int k; Ms m; u8 b[4];','u8 b[4]; int k; Ms m;'):
   O.append((h.replace('u32 (*m_72)(u32, int, int, int, int, void*, int*)','u32 (*m_72)(u32, int, int, int, int, Ms*, int*)').replace('struct Tt;',MS)+R8,'if (stub_00a5265c(t) != 1) return 2; Qk* q_ = t->m_12; if (!q_) return 3; %s %s fn_00a40114(b, y); fn_00a401b4(b + 1, n); %s u32 r = g_01531668_->m_72(q_->m_0, q_->m_8, 57344, 0, 0, &m, &k); if (r) return r; if (k == 0) return 301; return 0;'%(g,v,order)))
for n in ('u32',):
 A('00a52c10','Tq* t, const void* q, u32 n, u32 y','P2TqPKvjj',O,'u32',900)
