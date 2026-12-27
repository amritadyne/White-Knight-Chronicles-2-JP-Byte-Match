exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a,t='u32': stub(t,'stub_'+n,a)
X=lambda t,n,a: 'extern "C" %s fn_%s(%s);\n'%(t,n,a)
O=[]
for rt in ('int','void'):
 h='struct Bg { char z[4]; u8 m_4; }; struct St; '+''.join(X(rt,'00a4163c','St*, void*') for _ in (0,))+X(rt,'00a41278','St*, void*, u32')+U('00a4635c','St*, void*')+U('00a46304','St*, void*')
 for b in ('u32 r = stub_00a4635c(s, p + 96); if (r) return r; X(s, p + 112); r = stub_00a46304(s, p + 116); if (r) return r;','u32 e = stub_00a4635c(s, p + 96); if (e) return e; X(s, p + 112); e = stub_00a46304(s, p + 116); if (e) return e;'):
  O.append((h,('X(s, p); X(s, p + 4); X(s, p + 8); X(s, p + 12); X(s, p + 16); X(s, p + 20); Y(s, p + 24, 72); '+b+' Y(s, p + 124, 32); X(s, p + 156); return 0;').replace('X(','fn_00a4163c(').replace('Y(','fn_00a41278(')))
O=[(h.replace('\nextern "C" int fn_00a4163c','\nextern "C" int fn_00a4163c'),b) for h,b in O]
go('00a46514','St* s, char* p','P2StPc',O,'u32')
O=[]
for gd in GD('Bk','g_015346b8_'):
 h='struct Ce { u32 a, b, c, d; }; struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; Ce* m_12; u32* m_16; u32 m_20, m_24; };\n'+gd
 h2='#define g g_015346b8_\n'
 for b in ('if (g.m_8 != 1 || !g.m_12 || !g.m_16) return 1007 & 5; if (i > 255 || k >= g.m_20) return 1007 & 2; u32* q = &g.m_16[k]; u32 r; if (*q > g.m_24) r = 1003; else { if (i >= *q) *q = i + 1; r = 1002; Ce* e = &g.m_12[i + k * g.m_24]; if (!e->a) { r = 0; e->d = d; e->a = a; e->b = b; e->c = c; if (g.m_0) { g.m_0(i, k); r = 0; } } } return r & 1007;',
 'u32 r; if (g.m_8 != 1 || !g.m_12 || !g.m_16) r = 5; else if (i > 255 || k >= g.m_20) r = 2; else { u32* q = &g.m_16[k]; if (*q > g.m_24) r = 1003; else { if (i >= *q) *q = i + 1; Ce* e = &g.m_12[i + k * g.m_24]; if (e->a) r = 1002; else { e->d = d; e->a = a; e->b = b; e->c = c; if (g.m_0) g.m_0(i, k); r = 0; } } } return r ? 1007 : 0;'): O.append((h+h2,b))
 O.append((h+h2+'static inline u32 im(u32 i, u32 k, u32 a, u32 b, u32 c, u32 d) { if (g.m_8 != 1 || !g.m_12 || !g.m_16) return 5; if (i > 255 || k >= g.m_20) return 2; u32* q = &g.m_16[k]; if (*q > g.m_24) return 1003; if (i >= *q) *q = i + 1; Ce* e = &g.m_12[i + k * g.m_24]; if (e->a) return 1002; e->a = a; e->b = b; e->c = c; e->d = d; if (g.m_0) g.m_0(i, k); return 0; }\n','return im(i, k, a, b, c, d) ? 1007 : 0;'))
go('00a41ac4','u32 i, u32 k, u32 a, u32 b, u32 c, u32 d','jjjjjj',O,'u32',700)
O=[]
for gd in GD('Bk','g_015346b8_'):
 h='struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; void* m_12; u32* m_16; u32 m_20, m_24; };\n'+gd+U('00a41d7c','u32, u32, void*, void*')+'#define g g_015346b8_\n'
 for b in ('u32* q = &g.m_16[k]; if (!g.m_16) return 5; u32 i = *q; if (i > g.m_24) return 1003; *q = i + 1; u32 r = stub_00a41d7c(i, k, a, b); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r;','u32* t = g.m_16; u32* q = t + k; u32 r = 5; if (t) { u32 i = *q; r = 1003; if (i <= g.m_24) { *q = i + 1; r = stub_00a41d7c(i, k, a, b); if (r == 0) { *o = i; if (g.m_0) g.m_0(i, k); } } } return r;'): O.append((h,b))
go('00a41d8c','u32* o, u32 k, void* a, void* b','PjjPvS0_',O,'u32',600)
O=[]
for gd in GD('Bk','g_015346b8_'):
 h='struct Ce { u32 a, b, c, d; }; struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; Ce* m_12; u32* m_16; u32 m_20, m_24; void* m_28; int m_32; int m_36; void* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };\n'+gd+X('u32','00a40024','void*, u32')+X('void','00a4322c','')+U('00a41c5c','int, int, void (*)()')+'#define g g_015346b8_\n'
 for b in ('if (n > 256 || k > 256) return 2; if (g.m_8 != 1) { g.m_24 = n; g.m_20 = k; g.m_44 = a; g.m_72 = b; u32 r = fn_00a40024(&g.m_16, k * 4); if (r) return r; u32 e = fn_00a40024(&g.m_12, n * k * 16); if (e) return e; e = fn_00a40024(&g.m_40, g.m_44 * 3); if (e) return e; e = fn_00a40024(&g.m_28, n * k * 4); if (e) return e; g.m_8 = 1; g.m_36++; e = stub_00a41c5c(2, 0, fn_00a4322c); if (e) return e; g.m_48 = r; return r; } g.m_36++; return 0;',): 
  O+=[(h,b),(h,b.replace('g.m_8 = 1; g.m_36++;','g.m_36++; g.m_8 = 1;')),(h,b.replace('return r; } g.m_36++; return 0;','return r; } else { g.m_36++; return 0; }').replace('g.m_44 * 3','g.m_44 * 2 + g.m_44'))]
go('00a43094','u32 a, u32 n, u32 k, void* b','jjjPv',O,'u32',700)
O=[]
CS=['case 1: case 2: case 3: fn_00a401b4(b + 1, x); n = 3; break;','case 7: b[0] = t; fn_00a401b4(b + 1, x); fn_00a401b4(b + 3, y); n = 5; break;','case 8: case 9: case 10: b[0] = t; fn_00a401b4(b + 1, x); n = 3; break;']
H=X('void','00a401b4','u8*, u16')+X('void*','00bc8580','void*, const void*, u32')
for c in (['case 1: case 2: case 3: case 7: b[0] = t; fn_00a401b4(b + 1, x); n = 3; if (t == 7) { fn_00a401b4(b + 3, y); n = 5; } break;',CS[2]],[CS[0].replace('fn_','b[0] = t; fn_',1),CS[1],CS[2]]):
 O.append((H,'u8 b[548]; u32 n; switch (t) { %s default: return 2; } if (n > m || !p) return 2; fn_00bc8580(p, b, n); *o = n; return 0;'%' '.join(c)))
go('00a44d08','void* p, u32 m, u32* o, u8 t, u16 x, u16 y','PvjPjhtt',O,'u32',700)
