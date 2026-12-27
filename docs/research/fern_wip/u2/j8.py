src=open(__import__('os').environ['S']+'/u2/j7.py').read(); exec(src.split("O=[]\nfor mr in")[0]); exec('CN='+src.split("\nCN=")[1].split("\nO=[]\nfor cs")[0]); exec("MV="+src.split("\nMV=")[1].split("\ndef snd")[0])
import itertools,random
random.seed(3)
CNu=CN.replace('(*m_84)(void*, int)','(*m_84)(void*, u32)')
cs='case 0: k = 0; break; case 1: k = 1; break; case 2: k = 2; break; case 3: k = 3; break; case 5: k = 5; break; case 6: k = 6; break; case 7: k = 7; break; '
go('00a4944c','Cn* c, int, const u8* p, u32 n','P2CniPKhj',[(CNu+R8,'if (!n) return 52000; u32 k; switch (*p) { %s default: return 52000; } if (c->m_84) { u32 id = c->m_0; c->m_84(c->m_68, k); if (!stub_00a49414(id)) return 52003; } return 0;'%cs)],'u32',500)
O=[]
H=T0+U('00a44f68','u32, Tb*')+X('u32','00a40024','void*, u32')+X('void*','00bc8580','void*, const void*, u32')+X('int','00a3fc2c','void*')
for b in ('void* p; u32 r = 2; if (t) { r = 100; if (fn_00a40024(&p, t->m_4 * 4) == 0) { u32 n = t->m_4 * 4; fn_00bc8580(p, t->m_8, n); fn_00a3fc2c(&t->m_8); if (stub_00a44f68(i, t) == 0) { fn_00bc8580(t->m_8, p, n); fn_00a3fc2c(&p); r = 0; } } } return r;','void* p; if (!t) return 2; if (fn_00a40024(&p, t->m_4 * 4)) return 100; u32 k = t->m_4; void* q = t->m_8; u32 n = k * 4; fn_00bc8580(p, q, n); fn_00a3fc2c(&t->m_8); if (stub_00a44f68(i, t)) return 100; fn_00bc8580(t->m_8, p, n); fn_00a3fc2c(&p); return 0;','void* p; if (!t) return 2; if (fn_00a40024(&p, t->m_4 * 4)) return 100; u32 k = t->m_4; fn_00bc8580(p, t->m_8, k * 4); fn_00a3fc2c(&t->m_8); if (stub_00a44f68(i, t)) return 100; fn_00bc8580(t->m_8, p, k * 4); fn_00a3fc2c(&p); return 0;','void* p; if (!t) return 2; if (fn_00a40024(&p, t->m_4 * 4)) return 100; int n = t->m_4 * 4; fn_00bc8580(p, t->m_8, n); fn_00a3fc2c(&t->m_8); if (stub_00a44f68(i, t)) return 100; fn_00bc8580(t->m_8, p, n); fn_00a3fc2c(&p); return 0;'):
  O.append((H,b)); O.append((H,'Tb* t = t0; '+b))
go('00a45044','u32 i, Tb* t','jP2Tb',[o for o in O if 't0' not in o[1]],'u32')
go('00a45044','u32 i, Tb* t0','jP2Tb',[o for o in O if 't0' in o[1]],'u32')
O=[]
A='fn_00a401d8(p + 3, &y); fn_00a401d8(p + 5, &z); fn_00a401d8(p + 7, &w); '
C='if (c->m_96) { a.a = y; a.b = z; a.c = w; u32 id = c->m_0; c->m_96(c->m_68, x, &a, 1); if (!stub_00a49414(id)) r = 52003; } '
for v in ('u16 x; u16 w; u16 z; u16 y; u32 l; Ad a;',):
 for b in ('u8 t = *p; fn_00a401d8(p + 1, &x); switch (t) { case 0: fn_00a402dc(p + 3, &l); return 0; case 1: { u32 r = 0; %s %s return r; } } return 2;'%(A,C),
  'u8 t = *p; p++; fn_00a401d8(p, &x); p += 2; switch (t) { case 0: fn_00a402dc(p, &l); return 0; case 1: { u32 r = 0; %s %s return r; } } return 2;'%(A.replace('p + 3','p').replace('p + 5','p + 2').replace('p + 7','p + 4'),C),
  'u8 t = *p; u32 r = 2; fn_00a401d8(p + 1, &x); const u8* q = p + 3; switch (t) { case 0: fn_00a402dc(q, &l); return 0; case 1: r = 0; %s %s break; } return r;'%(A.replace('p + 3','q'),C),
  'u8 t = *p; fn_00a401d8(p + 1, &x); const u8* q = p + 3; u32 r = 2; if (t == 0) { fn_00a402dc(q, &l); return 0; } if (t == 1) { %s r = 0; %s } return r;'%(A.replace('p + 3','q'),C),
  'u8 t = *p; fn_00a401d8(p + 1, &x); if (t == 0) { fn_00a402dc(p + 3, &l); return 0; } if (t != 1) return 2; %s u32 r = 0; %s return r;'%(A,C)):
   O.append((CN+R8,v+b))
go('00a496e8','Cn* c, int, const u8* p','P2CniPKh',O,'u32',900)
O=[]
cond='(t == 2 || t == 3 || t == 4 || t == 53 || t == 50 || t == 51 || t == 52 || t == 54)'
T2='if (c->m_80) { u32 id = c->m_0; c->m_80(c->m_68, k, q, n - h); if (!stub_00a49414(id)) return 52003; } return 0;'
for z in ('u16 x; u16 k; ','u16 x; u32 k; '):
 for b in ('u32 h; const u8* q; if (%s && t != 10) { if (n <= 1) return 52000; fn_00a401d8(p, &x); k = x; h = 2; q = p + 2; } else if (t == 10) { k = 0xffff; h = 0; q = p; } else return 2; '%cond,'u32 h = 0; if (%s && t != 10) { if (n <= 1) return 52000; fn_00a401d8(p, &x); k = x; h = 2; } else if (t == 10) k = 0xffff; else return 2; const u8* q = p + h; '%cond,'if (%s && t != 10) { if (n <= 1) return 52000; u32 h = 2; fn_00a401d8(p, &x); p += 2; k = x; n -= 2; } else if (t == 10) k = 0xffff; else return 2; '%cond+'const u8* q = p; u32 h = 0; '):
  O.append((CN+R8,z+b+T2)); O.append((CN+R8,'u16 k; '+(b.replace('&x','&k').replace('k = x; ',''))+T2))
go('00a49848','Cn* c, int t, const u8* p, u32 n','P2CniPKhj',O,'u32',900)
O=[]
ps=['m.a = p->m_20;','m.b = p->m_16;','m.c = b;','m.d = 6;','m.tot = p->m_16 + 6;','m.cnt = 2;']
RQ='struct Rq { u8 m_0; char z[6]; u8 m_7; char y[3]; u8 m_11; char x[3]; u8 m_15; u16 m_16; void* m_20; };\n'
for _ in range(120):
  random.shuffle(ps)
  O.append((CN+R8+LK+MV+RQ,'u32 e = stub_00a4a400(); if (e) return e; u32 r = 2; Cn* c = stub_00a4957c(h); if (c) { u8 b[6]; Ms m; fn_00a40114(b, p->m_0); fn_00a40114(b + 1, p->m_7); fn_00a40114(b + 2, p->m_11); fn_00a40114(b + 3, p->m_15); fn_00a401b4(b + 4, p->m_16); %s r = c->m_152(c->m_120, 49, 0xffff, &m, 64); } stub_00a4a448(); return r;'%' '.join(ps)))
go('00a4aa48','u32 h, const Rq* p','jPK2Rq',O,'u32',700)
