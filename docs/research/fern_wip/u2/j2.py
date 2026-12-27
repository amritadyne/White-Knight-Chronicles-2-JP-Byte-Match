exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a,t='u32': stub(t,'stub_'+n,a)
X=lambda t,n,a: 'extern "C" %s fn_%s(%s);\n'%(t,n,a)
h='struct St; '+X('int','00a4163c','St*, void*')+X('int','00a41278','St*, void*, u32')+U('00a4635c','St*, void*')+U('00a46304','St*, void*')
h+='static inline u32 r1(St* s, void* p) { return stub_00a4635c(s, p); }\nstatic inline u32 r2(St* s, void* p) { return stub_00a46304(s, p); }\n'
O=[]
A='X(s, p); X(s, p + 4); X(s, p + 8); X(s, p + 12); X(s, p + 16); X(s, p + 20); Y(s, p + 24, 72); '
for b in ('u32 r = 0; u32 e = r1(s, p + 96); r = e; if (e == 0) { X(s, p + 112); e = r2(s, p + 116); r = e; if (e == 0) { Y(s, p + 124, 32); X(s, p + 156); } } return r;','u32 r; u32 e = r1(s, p + 96); if (e) r = e; else { X(s, p + 112); e = r2(s, p + 116); if (e) r = e; else { Y(s, p + 124, 32); X(s, p + 156); r = 0; } } return r;'):
 for q in (0,1):
  O.append((h,(A+(b if q else b.replace('r1(','stub_00a4635c(').replace('r2(','stub_00a46304('))).replace('X(','fn_00a4163c(').replace('Y(','fn_00a41278(')))
O.append((h+'static inline u32 im(St* s, char* p) { %s u32 r = stub_00a4635c(s, p + 96); if (r) return r; fn_00a4163c(s, p + 112); r = stub_00a46304(s, p + 116); if (r) return r; fn_00a41278(s, p + 124, 32); fn_00a4163c(s, p + 156); return 0; }\n'%A.replace('X(','fn_00a4163c(').replace('Y(','fn_00a41278('),'return im(s, p);'))
go('00a46514','St* s, char* p','P2StPc',O,'u32')
gd=GD('Bk','g_015346b8_')[0]
h='struct Ce { u32 a, b, c, d; }; struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; Ce* m_12; u32* m_16; u32 m_20, m_24; };\n'+gd
O=[]
for st in ('e->d = d; e->a = a; e->b = b; e->c = c;','e->a = a; e->b = b; e->c = c; e->d = d;'):
 for cp in ('if (i > 255 || g.m_20 <= k)','if (i > 255 || k >= g.m_20)'):
  for tail in ('if (g.m_0) g.m_0(i, k); return 0;','if (!g.m_0) return 0; g.m_0(i, k); return 0;'):
   for w in ('u32* q = g.m_16 + k; if (*q > g.m_24) return 1003; if (i >= *q) *q = i + 1;','u32* q = g.m_16 + k; if (*q > g.m_24) return 1003; if (*q <= i) *q = i + 1;'):
    O.append((h+'static inline u32 im(u32 i, u32 k, u32 a, u32 b, u32 c, u32 d) { if (g.m_8 != 1 || !g.m_12 || !g.m_16) return 5; %s return 2; %s Ce* e = &g.m_12[i + k * g.m_24]; if (e->a) return 1002; %s %s }\n'.replace('g.','g_015346b8_.')%(cp.replace('g.','g_015346b8_.'),w.replace('g.','g_015346b8_.'),st,tail.replace('g.','g_015346b8_.')),'return im(i, k, a, b, c, d) != 0 ? 1007 : 0;'))
go('00a41ac4','u32 i, u32 k, u32 a, u32 b, u32 c, u32 d','jjjjjj',O,'u32',1100)
h='struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; void* m_12; u32* m_16; u32 m_20, m_24; };\n'+gd+U('00a41d7c','u32, u32, void*, void*')
O=[(h,'u32* t = g.m_16; u32* q = t + k; if (!t) return 5; %s u32 r = stub_00a41d7c(i, k, a, b); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r;'.replace('g.','g_015346b8_.')%c.replace('g.','g_015346b8_.')) for c in ('u32 i = *q; if (g.m_24 < i) return 1003; *q = i + 1;','u32 i = (*q)++; if (g.m_24 < i) return 1003;','u32 i = *q; if (!(i <= g.m_24)) return 1003; *q = i + 1;','u32 i = *q; u32 m = g.m_24; if (i > m) return 1003; *q = i + 1;')]
go('00a41d8c','u32* o, u32 k, void* a, void* b','PjjPvS0_',O,'u32',600)
h='struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; void* m_12; u32* m_16; u32 m_20, m_24; void* m_28; int m_32; int m_36; void* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };\n'+gd+X('u32','00a40024','void*, u32')+X('void','00a4322c','')+U('00a41c5c','int, int, void (*)()')
O=[]
for n in ('n * k * 16','k * n * 16'):
 for sz in ('',):
  O.append((h,'if (n > 256 || k > 256) return 2; if (g.m_8 == 1) { g.m_36++; return 0; } g.m_24 = n; g.m_20 = k; g.m_44 = a; g.m_72 = b; u32 r = F(&g.m_16, k * 4); if (r) return r; u32 m = n * k; u32 e = F(&g.m_12, m * 16); if (e) return e; e = F(&g.m_40, g.m_44 * 3); if (e) return e; e = F(&g.m_28, m * 4); if (e) return e; g.m_36++; g.m_8 = 1; e = stub_00a41c5c(2, 0, fn_00a4322c); if (e) return e; g.m_48 = r; return r;'.replace('g.','g_015346b8_.').replace('F(','fn_00a40024(')))
  O.append((h+'static inline u32 al(void* p, u32 n) { return fn_00a40024(p, n); }\n',O[-1][1].replace('fn_00a40024(','al(')))
  O.append((O[-1][0],O[-1][1].replace('u32 r = al(','u32 r = 0; r = al(').replace('u32 e = al','u32 e; e = al')))
  x=O[0][1]
  O.append((h,'u32 r; if (n > 256 || k > 256) r = 2; else if (g.m_8 == 1) { g.m_36++; r = 0; } else { g.m_24 = n; g.m_20 = k; g.m_44 = a; g.m_72 = b; r = F(&g.m_16, k * 4); if (r == 0) { u32 m = n * k; u32 e = F(&g.m_12, m * 16); if (e == 0) { e = F(&g.m_40, g.m_44 * 3); if (e == 0) { e = F(&g.m_28, m * 4); if (e == 0) { g.m_36++; g.m_8 = 1; e = stub_00a41c5c(2, 0, fn_00a4322c); if (e == 0) { g.m_48 = r; return r; } } } } r = e; } } return r;'.replace('g.','g_015346b8_.').replace('F(','fn_00a40024(')))
go('00a43094','u32 a, u32 n, u32 k, void* b','jjjPv',O,'u32',900)
H=X('void','00a401b4','u8*, u16')+X('void*','00bc8580','void*, const void*, u32')
O=[]
E='if (n > m || !p) return 2; fn_00bc8580(p, b, n); *o = n; return 0;'
P='b[0] = t; fn_00a401b4(b + 1, x);'; Y='fn_00a401b4(b + 3, y); n = 5;'
for v in ('u8 b[512]; u32 n = 3; ',):
 O.append((H,v+'if (t == 1 || t == 2 || t == 3 || t == 7) { %s if (t == 7) { %s } } else if (t == 8 || t == 10 || t == 9) { %s } else return 2; '%(P,Y,P)+E))
 O.append((H,v+'if (t == 1 || t == 2 || t == 3) { %s } else if (t == 7) { %s %s } else if (t == 8 || t == 10 || t == 9) { %s } else return 2; '%(P,P,Y,P)+E))
 O.append((H,v.replace(' = 3','')+'if (t == 1 || t == 2 || t == 3 || t == 7) { %s n = 3; if (t == 7) { %s } } else if (t == 8 || t == 10 || t == 9) { %s n = 3; } else return 2; '%(P,Y,P)+E))
go('00a44d08','void* p, u32 m, u32* o, u8 t, u16 x, u16 y','PvjPjhtt',O,'u32',1100)
