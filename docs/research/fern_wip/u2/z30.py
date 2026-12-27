exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
LN='''struct Ln { Ln* n; Ln* p; };
static inline void rm(Ln* e) { Ln* n = e->n; if (e != n) { n->p = e->p; e->p->n = n; e->p = e; e->n = e; } }
'''
AD=['static inline void ad(Ln* h, Ln* e) { e->p = h; e->n = h->n; h->n->p = e; e->p->n = e; }\n','static inline void ad(Ln* h, Ln* e) { Ln* n = h->n; e->p = h; e->n = n; n->p = e; e->p->n = e; }\n']
SN='struct Sn : Ln { int m_8; int m_12; u8 m_16; char z[95]; void* m_112; int m_116; int m_120; }; struct Gc { char z[28]; Ln m_28; char z1[28]; int m_64, m_68, m_72; }; extern "C" { extern Gc g_01538a80_; Sn* fn_00a93b0c(int, const char*); void fn_00aa3420(int, int); void fn_00a96098(int, int); void fn_00a92520(); void fn_00a91634(); void fn_00a964e4(); void fn_00aa0490(int); void fn_00a9f28c(int); }\n'
O=[]
SR=[('',),(stub('void','stub_00a964e4',''),)]
for ad in AD:
 for m12 in ('0','1','2'):
  for q in ('s->m_112','a'):
   for lnk in ('Ln* l = s; ','' ):
    b='Sn* s = fn_00a93b0c(h, "Close"); if (s) { s->m_16 = 1; fn_00aa3420(h, 0); fn_00a96098(h, 1); fn_00a92520(); '
    r='rm(s);' if m12!='2' else 'Ln* n = s->n; s->m_12 = 0; if (s != n) { n->p = s->p; s->p->n = n; s->p = s; s->n = s; }'
    b+={'0':'s->m_12 = 0; '+r,'1':r+' s->m_12 = 0;','2':r}[m12]
    b+=' void* a = s->m_112; ad(&g_01538a80_.m_28, s); if (s->m_120) g_01538a80_.m_64--; if (a) { g_01538a80_.m_72--; fn_00a964e4(); } if (g_01538a80_.m_64 <= 0 && g_01538a80_.m_68 <= 0) fn_00aa0490(0); fn_00a91634(); if (a) fn_00a9f28c(1); }'
    if q!='a': b=b.replace('void* a = s->m_112; ad(&g_01538a80_.m_28, s);','ad(&g_01538a80_.m_28, s); void* a = s->m_112;')
    if lnk: b=b.replace('rm(s)','rm(l)').replace('fn_00a92520();','fn_00a92520(); Ln* l = s;').replace('.m_28, s)','.m_28, l)')
    O.append((LN+ad+SN,b))
G('00a96658','int h','i',O,w=1200)
sc,D=bat.score('00a96658',['#include "wkc2.h"\n'+h+'void f(int h) { %s }\n// as ._Z1fi 00a96658\n'%b for h,b in O]); print(sc)
