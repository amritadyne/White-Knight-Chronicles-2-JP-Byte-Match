exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/z23.py').read(); exec(t[t.index("NB='''"):t.index("O=[]\nfor g in")])
NB=NB.replace('void fn_00a96130(void*);','void fn_00a96130(void*); void fn_00a96398(Sn*); extern const char g_012043a0_[];')
O=[]
for g in ('extern Gc g_01538a80_','int xx_; } Gc g_01538a80_; extern "C" { extern int yy_'):
 for lp in ('for (int i = 0; i < n; i++) { Sn* s = b[i]; fn_00a96398(s); if (s->m_112) { int w = G.m_68; w += fn_00a9614c(q, s, C); G.m_68 = w; } }','for (int i = 0; i < n; i++) { Sn* s = b[i]; fn_00a96398(s); if (s->m_112) G.m_68 += fn_00a9614c(q, s, C); }','for (int i = 0; i < n; i++) { fn_00a96398(b[i]); if (b[i]->m_112) G.m_68 += fn_00a9614c(q, b[i], C); }'):
  for q in ('char* q = G.m_44;','Gc* g = &g_01538a80_; char* q = g->m_44;'):
   for z in ('G.m_64 = 0; G.m_68 = 0;','G.m_68 = 0; G.m_64 = 0;','G.m_64 = G.m_68 = 0;','G.m_68 = G.m_64 = 0;'):
    for C in ('"cat"','g_012043a0_'):
     b=(q+' fn_00a96130(q); '+z+' Sn** b = (Sn**)__builtin_alloca(G.m_8 * 4); int n = fn_00a93740(b); '+lp).replace('C)',C+')')
     b=b.replace('G.','g->') if 'Gc* g' in q else b.replace('G.','g_01538a80_.')
     O.append((NB%g,b))
G('00a964e4','','v',O,w=1500)
sc,D=bat.score('00a964e4',['#include "wkc2.h"\n'+h+'void f() { %s }\n// as ._Z1fv 00a964e4\n'%b for h,b in O]); print(sc[:48])
