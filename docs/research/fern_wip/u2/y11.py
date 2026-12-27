exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/y8.py').read(); exec(t[t.index("e=EE('sgxsys.c',1436"):t.index("O=[]")])
e=EE('sgxsys.c',1436,'overflow callback\\n').replace('fn_00aa5d44','stub_00aa5d44'); i0=t.index("h='''")
h=h.replace('extern char g_01538dd0_[];','').replace('#define g_sy (*(Sy*)g_01538dd0_)','extern "C" { extern Sy g_01538dd0_; }\n#define g_sy g_01538dd0_')
h=h.replace('void fn_00aa524c(int, u32, int, int);','')+stub('void','stub_00aa524c','int, u32, int, int')+'static __attribute__((noinline)) void stub_00aa5d44(void*, const char*, int, const char*, ...) { __asm__ volatile ("" : : : "memory"); }\n'
O=[]
for q in ('(Qu*)(g_sy.m_24 + i * 16)','(Qu*)(i * 16 + g_sy.m_24)','(Qu*)((u32)g_sy.m_24 + (u32)i * 16)','&((Qu*)g_sy.m_24)[i]'):
 for b in ('q->p[q->w].d = d; q->p[q->w].a = a; q->p[q->w].c = c; q->p[q->w].b = b;','Ev* v = &q->p[q->w]; v->d = d; v->a = a; v->c = c; v->b = b;','Ev* v = (Ev*)((u32)q->p + q->w * 16); v->d = d; v->a = a; v->c = c; v->b = b;','Ev* v = (Ev*)((u32)q->p + q->w * 16); v->a = a; v->b = b; v->c = c; v->d = d;'):
  w='fn_00a92520(); q->n++; q->w = (q->w + 1) % g_sy.m_28; fn_00a91634();'
  O.append((DL+h,'if (g_sy.m_12) { Qu* q = %s; if (g_sy.m_28 > q->n) { %s %s } else { %s } } else stub_00aa524c(a, b, c, d);'%(q,b,w,e)))
  O.append((DL+h,'if (g_sy.m_12) { Qu* q = %s; if (g_sy.m_28 <= q->n) { %s return; } %s %s return; } stub_00aa524c(a, b, c, d);'%(q,e,b,w)))
G('00aa5e18','int i, int a, u32 b, int c, int d','iijii',O,w=600)
