exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
U=lambda n,a,t='u32': stub(t,'stub_'+n,a)
X=lambda t,n,a: 'extern "C" %s fn_%s(%s);\n'%(t,n,a)
gd=GD('Bk','g_015346b8_')[0]
R=lambda s: s.replace('g.','g_015346b8_.')
h='struct Ce { u32 a, b, c, d; }; struct Bk { void (*m_0)(u32, u32); int m_4; u8 m_8; Ce* m_12; u32* m_16; u32 m_20, m_24; };\n'+gd
O=[]
for st in ('e->a = a; e->b = b; e->c = c; e->d = d;','e->d = d; e->a = a; e->b = b; e->c = c;'):
 for t in ('if (g.m_0) g.m_0(i, k); return 0;',):
  for w in ('u32* q = &g.m_16[k]; if (*q > g.m_24) return 1003; if (i >= *q) *q = i + 1;','if (g.m_16[k] > g.m_24) return 1003; if (i >= g.m_16[k]) g.m_16[k] = i + 1;'):
   for e in ('&g.m_12[i + k * g.m_24]','&g.m_12[k * g.m_24 + i]'):
    b='if (g.m_8 != 1) return 5; if (!g.m_12) return 5; if (!g.m_16) return 5; if (i > 255 || k >= g.m_20) return 2; %s Ce* e = %s; if (e->a) return 1002; %s %s'%(w,e,st,t)
    O.append((h,R(b)))
    O.append((h,R('u32 r = 5; if (g.m_8 == 1 && g.m_12 && g.m_16) { r = 2; if (i <= 255 && k < g.m_20) { r = 1003; u32* q = &g.m_16[k]; if (*q <= g.m_24) { if (i >= *q) *q = i + 1; r = 1002; Ce* e = %s; if (!e->a) { r = 0; %s if (g.m_0) { g.m_0(i, k); r = 0; } } } } } return r;'%(e,st))))
go('00a41ac4','u32 i, u32 k, u32 a, u32 b, u32 c, u32 d','jjjjjj',O,'u32',1100)
# 414bc
ST='struct St { u32 m_0; int m_4; u32 m_8; u32 m_12; int m_16; int m_20; int m_24; };\n#define ER(x) { s->m_24 = x; return 0; }\n'
h=ST+U('00a410f8','St*, u16*')+U('00a41278','St*, void*, u32')+X('u16','00a43938','const char*, int')
O=[]
for a in ('u16 n;',):
 for q in ('s->m_12 = o; if (s->m_24) return 0; if (((char*)o)[-1]) ER(9) return 1;',):
  for b in ('u32 o = s->m_12; if (s->m_0 != 0xABCDBCBA) ER(5) if (s->m_24) ER(s->m_24) if (!p) ER(2) u16 n; if (s->m_16 == 1) { n = fn_00a43938(p, 32767) + 1; if (n > 32766) ER(9) } stub_00a410f8(s, &n); if (s->m_24) ER(s->m_24) stub_00a41278(s, p, n); if (s->m_24 == 0 && ((char*)s->m_12)[-1] == 0) return 1; '+q,):
   O.append((h,b)); O.append((h.replace('u16 fn_00a43938','int fn_00a43938'),b))
   O.append((h.replace('u16 fn_00a43938','int fn_00a43938'),b.replace('n = fn_00a43938(p, 32767) + 1; if (n > 32766) ER(9)','int l = fn_00a43938(p, 32767) + 1; if ((u16)l > 32766) ER(9) n = l;')))
go('00a414bc','St* s, char* p','P2StPc',O,'u32',1100)
# 30ed8
O=[]
