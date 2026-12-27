import re
zz=open(__import__('os').environ['S']+'/u2/o4.py').read().replace('m.tot = n + l;','m.tot = l; m.tot += n;').replace("'u32 n;','int n;'","'int n;','int n;'")
zz=zz.replace("struct Qk { u32 m_0; int m_4; int m_8; }","struct Qk { u32 m_0; int m_4; u32 m_8; }").replace('(*m_32)(u32, int,','(*m_32)(u32, u32,').replace('(*m_72)(u32, int,','(*m_72)(u32, u32,')
i=zz.index("b='if (w - 4 > 2)"); j=zz.index("# 528d8")
exec(zz[:i]+zz[j:])
O=[]
MID='fn_00a40114(b, w); if (x) { fn_00a40114(b + 1, l | 128); fn_00a401b4(b + 2, x); n = 4; } else { fn_00a40114(b + 1, l); n = 2; } m.a = q; m.b = l; m.c = b; m.d = n; m.tot = l; m.tot += n; m.cnt = 2;'
for a in ('if (w - 4 > 2) return 52000; u32 er = stub_00a4a400(); if (er) return er; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[4]; Ms m; int n; MID r = CALL; } } stub_00a4a448(); return r;',
 'u32 r = 52000; if (w - 4 > 2) return r; r = stub_00a4a400(); if (r) return r; Cn* c = stub_00a4957c(h); if (!c) r = 2; else if (c->m_8 != 8) r = 52013; else { u8 b[4]; Ms m; int n; MID r = CALL; } stub_00a4a448(); return r;',
 'if (w - 4 > 2) return 52000; u32 r = stub_00a4a400(); if (r == 0) { u32 e = 2; Cn* c = stub_00a4957c(h); if (c) { e = 52013; if (c->m_8 == 8) { u8 b[4]; Ms m; int n; MID e = CALL; } } stub_00a4a448(); r = e; } return r;',
 'u32 r = 52000; if (w - 4 <= 2) { r = stub_00a4a400(); if (r == 0) { u32 e = 2; Cn* c = stub_00a4957c(h); if (c) { e = 52013; if (c->m_8 == 8) { u8 b[4]; Ms m; int n; MID e = CALL; } } stub_00a4a448(); r = e; } } return r;',
 'if (w - 4 > 2) return 52000; u32 er = stub_00a4a400(); if (er) return er; u32 r; Cn* c = stub_00a4957c(h); if (!c) r = 2; else { r = 52013; if (c->m_8 == 8) { u8 b[4]; Ms m; int n; MID r = CALL; } } stub_00a4a448(); return r;'):
  O.append((HD,a.replace('MID',MID).replace('CALL','c->m_152(c->m_120, 47, 0xffff, &m, 64)')))
for tt in ('u8','u32'): A('00a4a478','u32 h, u32 x, %s l, const void* q, u32 w'%tt,'jj%sPKvj'%('h' if tt=='u8' else 'j'),O,'u32',1500)
