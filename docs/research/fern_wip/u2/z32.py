exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z30.py').read(); exec(t[t.index("LN='''"):t.index("O=[]\nSR")])
O=[]
for ad in AD:
 for g in ('Gc* g = &g_01538a80_;','Gc& gg = g_01538a80_; Gc* g = &gg;','Ln* q = &g_01538a80_.m_28;'):
  for un in ('Ln* n = s->n; s->m_12 = 0; if (s != n) { n->p = s->p; s->p->n = n; s->p = s; s->n = s; }',):
   for a in ('void* a = s->m_112; ad(&g->m_28, s); if (s->m_120) g->m_64--; if (a) { g->m_72--; fn_00a964e4(); }','void* a = s->m_112; ad(&g->m_28, s); if (s->m_120) g->m_64--; if (s->m_112) { g->m_72--; fn_00a964e4(); }','ad(&g->m_28, s); void* a = s->m_112; if (s->m_120) g->m_64--; if (s->m_112) { g->m_72--; fn_00a964e4(); }','void* a = s->m_112; int c = s->m_120; ad(&g->m_28, s); if (c) g->m_64--; if (a) { g->m_72--; fn_00a964e4(); }'):
    for z in ('if (g->m_64 <= 0 && g->m_68 <= 0) fn_00aa0490(0); fn_00a91634(); if (A) fn_00a9f28c(1);',):
     for A in ('a','(int)a','(u32)a != 0'):
      b='Sn* s = fn_00a93b0c(h, "Close"); if (s) { s->m_16 = 1; fn_00aa3420(h, 0); fn_00a96098(h, 1); fn_00a92520(); '+un+g+a+z.replace('A',A)+' }'
      if 'q =' in g: b=b.replace('&g->m_28','q').replace('g->','g_01538a80_.')
      O.append((LN+ad+SN,b))
G('00a96658','int h','i',O,w=1200)
sc,D=bat.score('00a96658',['#include "wkc2.h"\n'+h+'void f(int h) { %s }\n// as ._Z1fi 00a96658\n'%b for h,b in O]); print(sc)
H='extern "C" { void sys_(); }\n'
FN='struct Fv { void* f; void* t; }; '
SQ='struct Sq { char z[56]; int (*m_56)(Sq*); char z1[16]; int m_76; char z2[5]; u8 m_85; }; extern "C" int fn_00a9a2cc(void*, Sq*, int);\n'
e=EE('sgxseq.c',2072,'infinity loop !!!\\n')
O=[]
for l in ('int i = 0; while (s->m_85 == 0 && s->m_76 <= 0) { if (s->m_56(s) <= 0 || i > 16384) break; i++; if (!fn_00a9a2cc(c, s, 1)) return; } if (i > 16383) { %s s->m_85 = 1; return; } if (s->m_56(s) <= 0) { s->m_85 = 1; return; } s->m_76 -= t;',
 'if (s->m_85 == 0) { int i; for (i = 0; s->m_85 == 0 && s->m_76 <= 0; ) { int r = s->m_56(s); if (r <= 0 || i == 16384) break; i++; if (!fn_00a9a2cc(c, s, 1)) return; } if (i >= 16384) { %s s->m_85 = 1; return; } } if (s->m_56(s) <= 0) { s->m_85 = 1; return; } s->m_76 -= t;',
 'int i = 0; while (s->m_85 == 0 && s->m_76 <= 0 && s->m_56(s) > 0 && i != 16384) { if (!fn_00a9a2cc(c, s, 1)) return; i++; } if (i >= 16384) { %s s->m_85 = 1; } else if (s->m_56(s) > 0) s->m_76 -= t; else s->m_85 = 1;',
 'int i = 0; while (s->m_85 == 0 && s->m_76 <= 0 && s->m_56(s) > 0 && i++ != 16384) { if (!fn_00a9a2cc(c, s, 1)) return; } if (i >= 16384) { %s s->m_85 = 1; } else if (s->m_56(s) > 0) s->m_76 -= t; else s->m_85 = 1;'):
  O.append((DL+SQ,l%e)); O.append((DL+SQ.replace('void*, Sq*, int','u32, Sq*, int'),(l%e).replace('(c, s','((u32)c, s')))
G('00a9b57c','void* c, Sq* s, int t','PvP2Sqi',O,w=1500)
