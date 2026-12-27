exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
HD=hh('const void*','u32','u8*','struct Ty*')
MID='fn_00a40114(b, w); if (x) { fn_00a40114(b + 1, l | 128); fn_00a401b4(b + 2, x); n = 4; } else { fn_00a40114(b + 1, l); n = 2; } m.a = q; m.b = l; m.c = b; m.d = n; m.tot = l; m.tot += n; m.cnt = 2;'
O=[]
for pre in ('if (w - 4 > 2) return 52000; ','if (w < 4 || w > 6) return 52000; ','if (w != 4 && w != 5 && w != 6) return 52000; ','switch (w) { case 4: case 5: case 6: break; default: return 52000; } '):
 for a in ('u32 er = stub_00a4a400(); if (er) return er; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { D MID r = CALL; } } stub_00a4a448(); return r;','u32 er = stub_00a4a400(); if (er == 0) { u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { D MID r = CALL; } } stub_00a4a448(); er = r; } return er;','u32 er = stub_00a4a400(); if (er) return er; er = 2; Cn* c = stub_00a4957c(h); if (c) { er = 52013; if (c->m_8 == 8) { D MID er = CALL; } } stub_00a4a448(); return er;'):
  for D in ('u8 b[4]; Ms m; int n;','Ms m; u8 b[4]; int n;'):
   O.append((HD,(pre+a).replace('D MID',D+' '+MID).replace('CALL','c->m_152(c->m_120, 47, 0xffff, &m, 64)')))
A('00a4a478','u32 h, u32 x, u8 l, const void* q, u32 w','jjhPKvj',O,'u32',100)
A('00a4a478','u32 h, u32 x, u8 l, const void* q, u8 w','jjhPKvh',O,'u32',100)
A('00a4a478','u32 h, u16 x, u8 l, const void* q, u32 w','jthPKvj',O,'u32',100)
