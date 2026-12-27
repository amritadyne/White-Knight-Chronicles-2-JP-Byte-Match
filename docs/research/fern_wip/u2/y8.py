exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
e=EE('sgxsys.c',1436,'overflow callback\\n')
print(repr(e))
h='''struct Ev { int a; u32 b; int c, d; }; struct Qu { Ev* p; int n; int w; int z; }; struct Sy { int z0; int m_4; int m_8; int m_12; int m_16; int m_20; u32 m_24; int m_28; }; extern "C" { void fn_00aa524c(int, u32, int, int); void fn_00a92520(); void fn_00a91634(); }
#define g_sy (*(Sy*)g_01538dd0_)
extern char g_01538dd0_[];
'''
O=[]
for b in ('q->p[q->w].d = d; q->p[q->w].a = a; q->p[q->w].c = c; q->p[q->w].b = b;','Ev* v = &q->p[q->w]; v->d = d; v->a = a; v->c = c; v->b = b;','Ev* v = &q->p[q->w]; v->a = a; v->b = b; v->c = c; v->d = d;'):
 for w in ('fn_00a92520(); q->n++; q->w = (q->w + 1) % g_sy.m_28; fn_00a91634();','fn_00a92520(); q->w = (q->w + 1) % g_sy.m_28; q->n++; fn_00a91634();'):
  O.append((DL+h,'if (!g_sy.m_12) { fn_00aa524c(a, b, c, d); return; } Qu* q = (Qu*)(g_sy.m_24 + i * 16); if (q->n >= g_sy.m_28) { %s return; } %s %s'%(e,b,w)))
  O.append((DL+h,'if (g_sy.m_12) { Qu* q = (Qu*)(g_sy.m_24 + i * 16); if (g_sy.m_28 > q->n) { %s %s } else { %s } } else fn_00aa524c(a, b, c, d);'%(b,w,e)))
G('00aa5e18','int i, int a, u32 b, int c, int d','iijii',O)
e1=EE('sgxsys.c',171,"can't allocate memory (%d)\\n",'n'); e2=EE('sgxsys.c',177,"alignment error (%X)\\n",'p')
h2='''struct Sy { int z0; int m_4; int m_8; int m_12; int m_16; }; extern "C" { extern void* (*g_0143157c_)(u32); void* fn_00bc80a0(void*, int, u32); void fn_00aa47f0(void*); extern Sy g_01538dd0_; }
'''
O=[]
for A in ('void* p = g_0143157c_(n);',):
 O.append(A+' if (!p) { %s return 0; } if ((u32)p & 15) { %s fn_00aa47f0(p); return 0; } if (z) fn_00bc80a0(p, 0, n); g_01538dd0_.m_16 += n; return p;'%(e1,e2))
 O.append(A+' if (p) { if ((u32)p & 15) { %s fn_00aa47f0(p); p = 0; } else { if (z) fn_00bc80a0(p, 0, n); g_01538dd0_.m_16 += n; } } else { %s } return p;'%(e2,e1))
G('00aa6780','int n, int z','ii',[(DL+h2,o) for o in O]+[(DL+h2.replace('(u32);','(int);'),o) for o in O],'void*')
e='''struct Tb { int a, b; }; extern "C" { extern Tb* g_013548dc_; int fn_00aa8158(const void*, const void*); void* fn_00aa6780(int, int); void fn_00bc9690(void*, u32, u32, int (*)(const void*, const void*)); void fn_00aa8188(); } struct Ts { int on; Tb* p; int n; }; extern "C" { extern Ts g_0153abc4_; }
'''
O=[]
for cp in ('Tb* s = g_013548dc_; if (s) { Tb* d = g_0153abc4_.p; do { *d++ = *s; s++; } while (s->a); }','if (g_013548dc_) { int i = 0; do { g_0153abc4_.p[i] = g_013548dc_[i]; i++; } while (g_013548dc_[i].a); }','if (g_013548dc_) for (int i = 0; g_013548dc_[i].a; i++) g_0153abc4_.p[i] = g_013548dc_[i];','for (Tb* s = g_013548dc_, *d = g_0153abc4_.p; s->a; s++, d++) *d = *s;'):
 for ct in ('int n = 0; for (Tb* t = g_013548dc_; t->a; t++) n++; g_0153abc4_.n = n;','int n = 0; for (; g_013548dc_[n].a; n++) g_0153abc4_.n++;','while (g_013548dc_[g_0153abc4_.n].a) g_0153abc4_.n++;'):
  O.append((e,'g_0153abc4_.n = 0; g_0153abc4_.on = 1; g_0153abc4_.p = 0; %s g_0153abc4_.p = (Tb*)fn_00aa6780(g_0153abc4_.n * 8, 1); if (!g_0153abc4_.p) { fn_00aa8188(); return 0; } %s fn_00bc9690(g_0153abc4_.p, g_0153abc4_.n, 8, fn_00aa8158); return 1;'%(ct,cp)))
G('00aa81d8','','v',O,'int',w=700)
