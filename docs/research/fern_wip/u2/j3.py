exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a,t='u32': stub(t,'stub_'+n,a)
X=lambda t,n,a: 'extern "C" %s fn_%s(%s);\n'%(t,n,a)
gd=GD('Bk','g_015346b8_')[0]
R=lambda s,ar: s.replace('g.','g_015346b8_[0].' if ar else 'g_015346b8_.')
h0='struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; void* m_12; u32* m_16; u32 m_20, m_24; void* m_28; int m_32; int m_36; void* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };\n'
O=[]
for ar in (0,1):
 g1=gd if not ar else gd.replace('g_015346b8_;','g_015346b8_[];')
 h=h0+g1+X('u32','00a40024','void*, u32')+X('void','00a4322c','')+U('00a41c5c','int, int, void (*)()')
 b='if (n > 256 || k > 256) return 2; if (g.m_8 == 1) { g.m_36++; return 0; } g.m_24 = n; g.m_20 = k; g.m_44 = a; g.m_72 = b; u32 r = F(&g.m_16, k * 4); if (r) return r; u32 m = n * k; u32 e = F(&g.m_12, m * 16); if (e) return e; e = F(&g.m_40, g.m_44 * 3); if (e) return e; e = F(&g.m_28, m * 4); if (e) return e; g.m_8 = 1; g.m_36++; e = stub_00a41c5c(2, 0, fn_00a4322c); if (e) return e; g.m_48 = r; return r;'.replace('F(','fn_00a40024(')
 O+=[(h,R(b,ar)),(h,R(b.replace('(&g.','((void*)(u32)&g.'),ar)),(h.replace('void*, u32','u32, u32'),R(b.replace('(&g.','((u32)&g.'),ar)),(h,'Bk* p = &g;'.replace('g',R('g.',ar)[:-1])+b.replace('g.','p->'))]
O+=[(h,b.replace('m_8 = 1; ','m_36++; ',1).replace('g_015346b8_.m_36++; e','g_015346b8_.m_8 = 1; e').replace('g_015346b8_[0].m_36++; e','g_015346b8_[0].m_8 = 1; e')) for h,b in O]
go('00a43094','u32 a, u32 n, u32 k, void* b','jjjPv',O,'u32',900)
h='struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; void* m_12; u32* m_16; u32 m_20, m_24; };\n'+gd+U('00a41d7c','u32, u32, void*, void*')
O=[(h,R(x,0)) for x in ('u32 r = 5; u32* t = g.m_16; u32* q = t + k; if (t) { u32 i = *q; r = 1003; if (g.m_24 >= i) { *q = i + 1; r = stub_00a41d7c(i, k, a, b); if (r == 0) { *o = i; if (g.m_0) g.m_0(i, k); } } } return r;','u32* t = g.m_16; u32* q = t + k; if (!t) return 5; const u32 i = *q; if (!(g.m_24 >= i)) return 1003; *q = i + 1; u32 r = stub_00a41d7c(i, k, a, b); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r;','u32* t = g.m_16; u32* q = t + k; if (!t) return 5; u32 i = *q; if (i - g.m_24 > 0 && i > g.m_24) return 1003; *q = i + 1; u32 r = stub_00a41d7c(i, k, a, b); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r;','u32* t = g.m_16; u32* q = t + k; if (!t) return 5; if (*q > g.m_24) return 1003; u32 i = *q; *q = i + 1; u32 r = stub_00a41d7c(i, k, a, b); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r;','u32* t = g.m_16; u32* q = t + k; if (!t) return 5; if (*q > g.m_24) return 1003; u32 i = (*q)++; u32 r = stub_00a41d7c(i, k, a, b); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r;','if (!g.m_16) return 5; if (g.m_16[k] > g.m_24) return 1003; u32 i = g.m_16[k]; g.m_16[k] = i + 1; u32 r = stub_00a41d7c(i, k, a, b); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r;','if (!g.m_16) return 5; if (g.m_16[k] > g.m_24) return 1003; u32 i = g.m_16[k]++; u32 r = stub_00a41d7c(i, k, a, b); if (r) return r; *o = i; if (g.m_0) g.m_0(i, k); return r;')]
go('00a41d8c','u32* o, u32 k, void* a, void* b','PjjPvS0_',O,'u32',600)
h='struct Ce { u32 a, b, c, d; }; struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; Ce* m_12; u32* m_16; u32 m_20, m_24; };\n'+gd
im='static inline u32 im(u32 i, u32 k, u32 a, u32 b, u32 c, u32 d) { if (g.m_8 != 1 || !g.m_12 || !g.m_16) return 5; if (i > 255 || k >= g.m_20) return 2; if (g.m_16[k] > g.m_24) return 1003; if (i >= g.m_16[k]) g.m_16[k] = i + 1; Ce* e = &g.m_12[i + k * g.m_24]; if (e->a) return 1002; e->a = a; e->b = b; e->c = c; e->d = d; if (g.m_0) g.m_0(i, k); return 0; }\n'
b0='u32 r; if (g.m_8 != 1 || !g.m_12 || !g.m_16) r = 5; else if (i > 255 || k >= g.m_20) r = 2; else { u32* q = &g.m_16[k]; if (*q > g.m_24) r = 1003; else { if (i >= *q) *q = i + 1; Ce* e = &g.m_12[i + k * g.m_24]; r = 1002; if (!e->a) { e->d = d; e->a = a; e->b = b; e->c = c; r = 0; if (g.m_0) { g.m_0(i, k); r = 0; } } } } '
O=[]
for ex in ('-(R != 0) & 1007','(R != 0) * 1007','R & 1007','(int)(-(int)(R != 0) & 1007)','((R | -R) >> 31) * 1007','(int)(R | -R) >> 31 & 1007'):
 O.append((h+R(im,0),'u32 r = im(i, k, a, b, c, d); return %s;'%ex.replace('R','r'))); O.append((h,R(b0,0)+'return %s;'%ex.replace('R','r')))
go('00a41ac4','u32 i, u32 k, u32 a, u32 b, u32 c, u32 d','jjjjjj',O,'u32',1100)
