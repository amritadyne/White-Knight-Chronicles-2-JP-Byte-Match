exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z30.py').read(); exec(t[t.index("LN='''"):t.index("O=[]\nSR")])
SN=SN.replace('int m_116; int m_120;','int m_116; void* m_120;')
SN=SN.replace('void fn_00a96098(int, int); ','').replace('void stub_00a964e4(); ','')+stub('void','stub_00a96098','int, int')+stub('void','stub_00a964e4','')
O=[]
for ad in AD:
 for gd in (0,1):
  for un in ('Ln* n = s->n; s->m_12 = 0; if (s != n) { n->p = s->p; s->p->n = n; s->p = s; s->n = s; } ','Ln* n = s->n; s->m_12 = 0; if (n != s) { n->p = s->p; s->p->n = n; s->p = s; s->n = s; } ','s->m_12 = 0; rm(s); ','s->m_12 = 0; { Ln* l = s; Ln* n = l->n; if (l != n) { n->p = l->p; l->p->n = n; l->p = l; l->n = l; } }'):
   for a in ('void* a = s->m_112; ad(&G.m_28, s); if (s->m_120) G.m_64--; if (a) { G.m_72--; stub_00a964e4(); }','void* a = s->m_112; ad(&G.m_28, s); if (s->m_120) G.m_64--; if (s->m_112) { G.m_72--; stub_00a964e4(); }','ad(&G.m_28, s); void* a = s->m_112; if (s->m_120) G.m_64--; if (a) { G.m_72--; stub_00a964e4(); }'):
     b='Sn* s = fn_00a93b0c(h, "Close"); if (s) { s->m_16 = 1; fn_00aa3420(h, 0); stub_00a96098(h, 1); fn_00a92520(); '+un+a+'if (G.m_64 <= 0 && G.m_68 <= 0) fn_00aa0490(0); fn_00a91634(); if (a) fn_00a9f28c(1); }'
     b=b.replace('G.','g_01538a80_.' if gd<2 else 'g_01538a80_[0].')
     sn=SN.replace('extern Gc g_01538a80_; ','').replace('extern "C"','Gc g_01538a80_ = {{1}};\nextern "C"') if gd==1 else SN.replace('extern Gc g_01538a80_;','extern Gc g_01538a80_[];') if gd==2 else SN
     O.append((LN+ad+sn,b))
X=[]
for h,b in O[24+12+6:24+12+9]+O[12+6:12+9]:
 for a in ('int, int','int, u32','int, bool','int, u8','int, s64','int, char','s64, int','u32, int','s64, s64'):
  for r in ('void','int'):
   X.append((h.replace('void stub_00a96098(int, int);',r+' stub_00a96098(%s);'%a).replace('void __attribute__((noinline)) stub_00a96098(int, int)',r+' __attribute__((noinline)) stub_00a96098(%s)'%a),b))
O=X
G('00a96658','int h','i',O,w=1200)
sc,D=bat.score('00a96658',['#include "wkc2.h"\n'+h+'void f(int h) { %s }\n// as ._Z1fi 00a96658\n'%b for h,b in O]); print(sc)
