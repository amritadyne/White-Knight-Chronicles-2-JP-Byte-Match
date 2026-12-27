exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
E='extern "C" { u32 fn_00a2e6f8(u32); u32 fn_00a32a04(); u32 fn_00a329c8(); }\nstatic inline u32 g1() { return fn_00a2e6f8(fn_00a32a04()); }\nstatic inline u32 g2() { return fn_00a2e6f8(fn_00a329c8()); }\n'
go('00a2b070','u32* o, int a','Pji',[(E+'struct Ft { int z[12]; u32 (*m_48)(int); }; '+gd,b.replace('G','g_01531660_')) for gd in GD('Ft*','g_01531660_','{(Ft*)1}') for b in ('u32 r = g1(); if (r) return r; if (!o) return 3; u32 e; if (G) { *o = G->m_48(a); e = 0; } else { *o = 0; e = 15; } r = g2(); if (r) return r; return e;','u32 r = g1(); if (r) return r; if (!o) return 3; u32 e = 0; if (G) *o = G->m_48(a); else { e = 15; *o = 0; } u32 q = g2(); return q ? q : e;')],'u32')
O=[(E+'extern "C" { u32 fn_00a2d648(u32, int*, u32*, u16*, u16*); u32 fn_00a33464(u32, u32); }\n','u32 e = g1(); if (e) return e; '+d+' u32 r = fn_00a2d648(a, &p, &q, &x, &y); if (r == 0) r = fn_00a33464(q, b); '+z) for d in ('u32 q; int p; u16 y, x;','int p; u32 q; u16 x, y;','u16 x, y; int p; u32 q;') for z in ('e = g2(); if (e) return e; return r;','u32 k = g2(); return k ? k : r;')]
go('00a2c424','u32 a, u32 b','jj',O,'u32')
GX='struct Gx { char z[4228]; u32 m_4228; }; extern "C" { extern Gx* g_014313c0_[]; }\n'
for a,off,call in (('00a2c7cc',188,'s->m_200 == 1 ? K(s, x, 4) : K(s, x, 2)'),('00a2c8bc',188,'K(s, x, 1)'),('00a2c9b4',364,'K(s, x)')):
 S1='struct Ss { char z[%d]; int m_x; int y[2]; int m_200; };\n'%off
 k='fn_00a368b4' if a=='00a2c9b4' else 'fn_00a3625c'
 O=[(E+GX+S1+'extern "C" u32 %s(Ss*, u32%s);\n'%(k,'' if 'b4' in k else ', int'),('u32 e = g1(); if (e) return e; u32 r = CALL; '+c+z).replace('CALL',call).replace('K(',k+'(')) for c in ('if (s->m_x && r && r != 31) g_014313c0_[0]->m_4228 = 0; ','if (s->m_x != 0 && r != 0 && r != 31) g_014313c0_[0]->m_4228 = e; ') for z in ('e = g2(); if (e) return e; return r;','u32 q = g2(); return q ? q : r;','u32 q = g2(); if (q) return q; return r;')]
 if '200' in call: O+=[(h,b.replace('u32 r = '+call.replace('K(',k+'(')+';','u32 r; if (s->m_200 == 1) r = %s(s, x, 4); else r = %s(s, x, 2);'%(k,k))) for h,b in O]
 go(a,'Ss* s, u32 x','P2Ssj',O,'u32')
O=[]
GS='struct Pr { u32 a, b; }; struct E16 { char z[16]; }; struct Cf { char m_0[256]; u8 m_256; char y[15]; void (*m_272)(E16*); }; struct L3 { char b[256]; u32 m_256[2]; void (*m_264)(void*); }; struct Gs { char z[1408]; char m_1408[256]; void (*m_1664)(E16*); E16 m_1668[16]; u32 m_1924, m_1928; }; '
EX='extern "C" { void fn_00bc80a0(void*, int, u32); void fn_00bc8af0(void*, const void*, u32); void fn_00a3cfac(u32*, const u8*); u32 fn_00a3e2c0(L3*); void fn_00a3224c(void*); u32 fn_00a2e6f8(u32); void fn_00a3cf08(E16*, %s); }\n'
for gd in GD('Gs','g_01531688_'):
 for st in (stub('u32','stub_00a31fb8','int'),):
  for b in ('if (!s || !s->m_272) return 3; u32 r; if (s->m_256) { L3 l; fn_00bc80a0(&l, 0, 268); fn_00bc8af0(l.b, s, 256); fn_00a3cfac(l.m_256, &s->m_256); l.m_264 = fn_00a3224c; r = fn_00a2e6f8(fn_00a3e2c0(&l)); } else { fn_00bc8af0(g_01531688_.m_1408, s, 256); r = stub_00a31fb8(0); } if (!r) g_01531688_.m_1664 = s->m_272; return r;','if (!s || !s->m_272) return 3; u32 r; L3 l; fn_00bc80a0(&l, 0, 268); if (s->m_256) { fn_00bc8af0(l.b, s, 256); fn_00a3cfac(l.m_256, &s->m_256); l.m_264 = fn_00a3224c; r = fn_00a2e6f8(fn_00a3e2c0(&l)); } else { fn_00bc8af0(g_01531688_.m_1408, s, 256); r = stub_00a31fb8(0); } if (!r) g_01531688_.m_1664 = s->m_272; return r;'):
   O.append((GS+gd+EX%'u64'+st,b))
go('00a32148','const Cf* s','PK2Cf',O,'u32')
O=[]
for gd in GD('Gs','g_01531688_'):
 for ty,x in (('Pr','s->m_0[i]'),('u64','((u64)s->m_0[i].a << 32) | s->m_0[i].b')):
  for tl in ('g.m_1924 = s->m_128; g.m_1928 = fn_00a2e6f8(s->m_132);',):
   for l in ('for (int i = 0; i < 16; i++) fn_00a3cf08(&g.m_1668[i], X);',):
    O.append((GS+'struct Cx { Pr m_0[16]; u32 m_128, m_132; };\n'+gd+EX%ty,('fn_00bc80a0(g.m_1408, 0, 256); '+l.replace('X',x)+tl+' g.m_1664(g.m_1668); g.m_1664 = 0;').replace('g.','g_01531688_.')))
go('00a3224c','const Cx* s','PK2Cx',O,'void')
O=[]
for gd in GD('Gs','g_01531688_'):
 for nm,r in (('Pr',1),):
  for x in ('g.m_1932[i]','e'):
   for l in ('for (int i = 0; i < 256; i++) { E32* e = &g.m_1932[i]; IF }','for (E32* e = g.m_1932; e != g.m_1932 + 256; e++) { IF }','E32* e = g.m_1932; for (int i = 0; i < 256; i++, e++) { IF }'):
    for c in ('if (fn_00a3ce74(e->m_4, k) && e->m_0 == 2 && (u16)(id ^ e->m_12) == 0) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }','if (fn_00a3ce74(e->m_4, k) && e->m_0 == 2 && (u16)id == (u16)e->m_12) { fn_00a43fc8(&e->m_16, &e->m_24); e->m_0 = 3; return; }'):
     O.append(('struct Pr { u32 a, b; }; struct E32 { u8 m_0; Pr m_4; u32 m_12; Pr m_16, m_24; }; struct Gs { char z[1932]; E32 m_1932[256]; }; '+gd+'extern "C" { int fn_00a3ce2c(Pr); int fn_00a3ce74(Pr, Pr); void fn_00a43fc8(Pr*, Pr*); }\n',('if (fn_00a3ce2c(k)) return; '+l.replace('IF',c)).replace('g.','g_01531688_.')))
go('00a331e0','Pr k, u32 id','2Prj',O,'void')
O=[('struct Qx { char z[1100]; void* m_1100; }; struct Ft { int z[42]; void (*m_168)(void*, const char*, const char*, u16); }; '+gd+'extern "C" void fn_00a401d8(const void*, u16*);\n',b.replace('G','g_01531664_')) for gd in GD('Ft*','g_01531664_','{(Ft*)1}') for b in ('u16 n = 0; fn_00a401d8(b, &n); u16 r = n + 2; if (q && q->m_1100 && G) G->m_168(q->m_1100, a + 1, b + 2, n); return r;','u16 n = 0; fn_00a401d8(b, &n); int r = n + 2; if (q && q->m_1100 && G) G->m_168(q->m_1100, a + 1, b + 2, n); return (u16)r;')]
go('00a388ac','Qx* q, int, const char* a, const char* b','P2QxiPKcS2_',O,'int'); 
