exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
e='''struct Tb { int a, b; }; extern "C" { extern Tb g_013548dc_[]; int fn_00aa8158(const void*, const void*); int fn_00aa6780(int, int); void fn_00bc9690(void*, u32, u32, int (*)(const void*, const void*)); void fn_00aa8188(); } struct Ts { int on; Tb* p; int n; }; extern "C" { extern Ts g_0153abc4_; }
'''
O=[]
for cp in ('for (Tb* s = g_013548dc_, *d = g_0153abc4_.p; s->a; s++, d++) *d = *s;','for (int i = 0; g_013548dc_[i].a; i++) g_0153abc4_.p[i] = g_013548dc_[i];'):
 for ct in ('int n = 0; for (Tb* t = g_013548dc_; t->a; t++) n++; g_0153abc4_.n = n;','int n = 0; for (; g_013548dc_[n].a; n++) g_0153abc4_.n++;','while (g_013548dc_[g_0153abc4_.n].a) g_0153abc4_.n++;','for (int i = 0; g_013548dc_[i].a; i++) g_0153abc4_.n++;','int n; for (n = 0; g_013548dc_[n].a; n++) ; g_0153abc4_.n = n;'):
  for pp in ('int p = fn_00aa6780(g_0153abc4_.n * 8, 1); g_0153abc4_.p = (Tb*)p; if (!p) { fn_00aa8188(); return 0; }','g_0153abc4_.p = (Tb*)fn_00aa6780(g_0153abc4_.n * 8, 1); if (!g_0153abc4_.p) { fn_00aa8188(); return 0; }'):
   O.append((e,'g_0153abc4_.on = 1; g_0153abc4_.p = 0; g_0153abc4_.n = 0; %s %s %s fn_00bc9690(g_0153abc4_.p, g_0153abc4_.n, 8, fn_00aa8158); return 1;'%(ct,pp,cp)))
G('00aa81d8','','v',O,'int',w=700)
t=open(S+'/u2/y8.py').read(); exec(t[t.index("e=EE('sgxsys.c',1436"):t.index("O=[]")])
e=EE('sgxsys.c',1436,'overflow callback\\n'); i0=t.index("h='''")
h=h.replace('extern char g_01538dd0_[];','').replace('#define g_sy (*(Sy*)g_01538dd0_)','extern "C" { extern Sy g_01538dd0_; }\n#define g_sy g_01538dd0_')
O=[]
for q in ('(Qu*)(g_sy.m_24 + i * 16)','(Qu*)(i * 16 + g_sy.m_24)','(Qu*)((u32)g_sy.m_24 + (u32)i * 16)','&((Qu*)g_sy.m_24)[i]'):
 for b in ('q->p[q->w].d = d; q->p[q->w].a = a; q->p[q->w].c = c; q->p[q->w].b = b;','Ev* v = &q->p[q->w]; v->d = d; v->a = a; v->c = c; v->b = b;','Ev* v = (Ev*)((u32)q->p + q->w * 16); v->d = d; v->a = a; v->c = c; v->b = b;','Ev* v = (Ev*)((u32)q->p + q->w * 16); v->a = a; v->b = b; v->c = c; v->d = d;'):
  w='fn_00a92520(); q->n++; q->w = (q->w + 1) % g_sy.m_28; fn_00a91634();'
  O.append((DL+h,'if (g_sy.m_12) { Qu* q = %s; if (g_sy.m_28 > q->n) { %s %s } else { %s } } else fn_00aa524c(a, b, c, d);'%(q,b,w,e)))
  O.append((DL+h,'if (g_sy.m_12) { Qu* q = %s; if (g_sy.m_28 <= q->n) { %s return; } %s %s return; } fn_00aa524c(a, b, c, d);'%(q,e,b,w)))
G('00aa5e18','int i, int a, u32 b, int c, int d','iijii',O,w=600)
