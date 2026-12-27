exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a,t='u32': stub(t,'stub_'+n,a)
X=lambda t,n,a: 'extern "C" %s fn_%s(%s);\n'%(t,n,a)
T0='struct En { u16 a, b; }; struct Tb { int m_0; u32 m_4; En* m_8; };\n'
O=[]
for mr in ('void*','void'):
 for fr in ('int','void'):
  O.append((T0+U('00a44f68','u32, Tb*')+X('u32','00a40024','void*, u32')+X(mr,'00bc8580','void*, const void*, u32')+X(fr,'00a3fc2c','void*'),'void* p; if (!t) return 2; if (fn_00a40024(&p, t->m_4 * 4)) return 100; u32 n = t->m_4 * 4; fn_00bc8580(p, t->m_8, n); fn_00a3fc2c(&t->m_8); if (stub_00a44f68(i, t)) return 100; fn_00bc8580(t->m_8, p, n); fn_00a3fc2c(&p); return 0;'))
go('00a45044','u32 i, Tb* t','jP2Tb',O,'u32')
CN='struct Ad { u32 a, b, c; }; struct Cn { u32 m_0; int z1; int m_8; int z2[14]; void* m_68; int z3[2]; void (*m_80)(void*, u16, const u8*, u32); void (*m_84)(void*, int); int z4[2]; void (*m_96)(void*, u16, Ad*, int); int z5[5]; void* m_120; int z6[2]; int (*m_132)(u32, void*); void (*m_136)(u32, int); int (*m_140)(u32, void*); int z7[2]; u32 (*m_152)(void*, int, u16, void*, int); int z8[3]; int (*m_168)(void*); };\n'
R8=X('void','00a401d8','const u8*, u16*')+X('void','00a402dc','const u8*, u32*')+U('00a49414','u32','int')+X('void','00a40114','u8*, u8')+X('void','00a401b4','u8*, u16')
LK=U('00a4a400','')+stub('void','stub_00a4a448','')+U('00a4957c','u32','Cn*')
O=[]
for cs in ('case 0: k = 0; break; case 1: k = 1; break; case 2: k = 2; break; case 3: k = 3; break; case 5: k = 5; break; case 6: k = 6; break; case 7: k = 7; break; ',):
 for b in ('if (!n) return 52000; int k; switch (*p) { %s default: return 52000; } if (c->m_84) { u32 id = c->m_0; c->m_84(c->m_68, k); if (!stub_00a49414(id)) return 52003; } return 0;'%cs,'u32 r = 52000; int k; if (n) { switch (*p) { %s default: return r; } r = 0; if (c->m_84) { u32 id = c->m_0; c->m_84(c->m_68, k); if (!stub_00a49414(id)) r = 52003; } } return r;'%cs): O.append((CN+R8,b))
go('00a4944c','Cn* c, int, const u8* p, u32 n','P2CniPKhj',O,'u32',500)
O=[]
for od in ('a.a = y; a.b = z; a.c = w;','a.b = z; a.c = w; a.a = y;','a.c = w; a.b = z; a.a = y;','a.b = z; a.a = y; a.c = w;'):
 for v in ('u16 x, w, z, y; u32 l; Ad a;','u16 x; u16 w; u16 z; u16 y; u32 l; Ad a;'):
  O.append((CN+R8,'%s u8 t = *p; fn_00a401d8(p + 1, &x); u32 r = 2; if (t == 0) { fn_00a402dc(p + 3, &l); r = 0; } else if (t == 1) { fn_00a401d8(p + 3, &y); fn_00a401d8(p + 5, &z); fn_00a401d8(p + 7, &w); r = 0; if (c->m_96) { %s u32 id = c->m_0; c->m_96(c->m_68, x, &a, 1); r = stub_00a49414(id) ? 0 : 52003; } } return r;'%(v,od)))
go('00a496e8','Cn* c, int, const u8* p','P2CniPKh',O,'u32',500)
O=[]
for sw in ('switch (t) { case 10: k = 0xffff; h = 0; break; case 2: case 3: case 4: case 50: case 51: case 52: case 53: case 54: if (n <= 1) return 52000; fn_00a401d8(p, &x); k = x; h = 2; break; default: return 2; }','if (t == 2 || t == 3 || t == 4 || t == 53 || t == 50 || t == 51 || t == 52 || t == 54) { if (n <= 1) return 52000; fn_00a401d8(p, &x); k = x; h = 2; } else if (t == 10) { k = 0xffff; h = 0; } else return 2;','if ((t == 2 || t == 3 || t == 4 || t == 53 || t == 50 || t == 51 || t == 52 || t == 54) && t != 10) { if (n <= 1) return 52000; fn_00a401d8(p, &x); k = x; h = 2; } else if (t == 10) { k = 0xffff; h = 0; } else return 2;'):
 for kt in ('u16','u32'):
  O.append((CN+R8,'u16 x; %s k; u32 h; %s if (c->m_80) { u32 id = c->m_0; c->m_80(c->m_68, k, p + h, n - h); if (!stub_00a49414(id)) return 52003; } return 0;'%(kt,sw)))
go('00a49848','Cn* c, int t, const u8* p, u32 n','P2CniPKhj',O,'u32',500)
# 4a478/4b1fc/4aa48 msg senders
MV='struct Mv { u32 v; u32 l; void* p; u32 pl; }; struct Ms { void* a; u32 b; void* c; u32 d; int z[12]; u32 tot; u32 cnt; };\n'
def snd(op,pre,ck,mk): return pre+' u32 r = stub_00a4a400(); if (r) return r; %s stub_00a4a448(); return r;'
O=[]
for od in ('m.a = q; m.c = b; m.tot = l + n; m.cnt = 2; m.b = l; m.d = n;','m.a = q; m.b = l; m.c = b; m.d = n; m.tot = l + n; m.cnt = 2;'):
 for v in ('u8 b[4]; Ms m;',):
  b='if (w - 4 > 2) return 52000; u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { %s u32 n; fn_00a40114(b, w); if (x) { fn_00a40114(b + 1, l | 128); fn_00a401b4(b + 2, x); n = 4; } else { fn_00a40114(b + 1, l); n = 2; } %s r = c->m_152(c->m_120, 47, 0xffff, &m, 64); } } stub_00a4a448(); return r;'%(v,od)
  O.append((CN+R8+LK+MV,b)); O.append((CN+R8+LK+MV,b.replace('u32 e = stub_00a4a400(); if (e) return e; u32 r = 2;','u32 r = stub_00a4a400(); if (r) return r; r = 2;')))
for t in ('u8','u32'): go('00a4a478','u32 h, u32 x, %s l, void* q, u32 w'%t,'jj%sPvj'%('h' if t=='u8' else 'j'),O,'u32',500)
O=[]
for od in ('m.a = q; m.c = b; m.tot = l + n; m.cnt = 2; m.b = l; m.d = n;',):
 for lt in ('u8 l = (e - s) / 8 + 1;','u32 l = (e - s) / 8 + 1;'):
  b='if (!q || !e || e <= s || e > 0xffff) return 2; u32 r = stub_00a4a400(); if (r) return r; r = 2; Cn* c = stub_00a4957c(h); if (c) { r = 52013; if (c->m_8 == 8) { u8 b[3]; Ms m; u32 n; %s if (s) { fn_00a40114(b, l | 128); fn_00a401b4(b + 1, s); n = 3; } else { fn_00a40114(b, l); n = 1; } %s r = c->m_152(c->m_120, 58, 0xffff, &m, 64); } } stub_00a4a448(); return r;'%(lt,od if 'u8' in lt else od.replace('= l + n','= (u8)l + n').replace('m.b = l','m.b = (u8)l'))
  O.append((CN+R8+LK+MV,b))
go('00a4b1fc','u32 h, u32 s, u32 e, void* q','jjjPv',O,'u32',500)
O=[]
for od in ('m.a = p->m_20; m.b = p->m_16; m.c = b; m.d = 6; m.tot = p->m_16 + 6; m.cnt = 2;','m.c = b; m.d = 6; m.a = p->m_20; m.b = p->m_16; m.tot = p->m_16 + 6; m.cnt = 2;'):
 for e in ('u32 e = stub_00a4a400(); if (e) return e; u32 r = 2;','u32 r = stub_00a4a400(); if (r) return r; r = 2;'):
  O.append((CN+R8+LK+MV+'struct Rq { u8 m_0; char z[6]; u8 m_7; char y[3]; u8 m_11; char x[3]; u8 m_15; u16 m_16; void* m_20; };\n',e+' Cn* c = stub_00a4957c(h); if (c) { u8 b[6]; Ms m; fn_00a40114(b, p->m_0); fn_00a40114(b + 1, p->m_7); fn_00a40114(b + 2, p->m_11); fn_00a40114(b + 3, p->m_15); fn_00a401b4(b + 4, p->m_16); %s r = c->m_152(c->m_120, 49, 0xffff, &m, 64); } stub_00a4a448(); return r;'%od))
go('00a4aa48','u32 h, const Rq* p','jPK2Rq',O,'u32',500)
