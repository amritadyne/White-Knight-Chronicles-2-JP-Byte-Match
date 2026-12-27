exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/z30.py').read(); exec(t[t.index("LN='''"):t.index("SN='struct")])
O=[]
for ad in AD+['static inline void ad(Ln* h, Ln* e) { e->p = h; e->n = h->n; e->n->p = e; e->p->n = e; }\n']:
 for gd in (0,1):
  for m54 in ('s8','char','volatile s8'):
   for sp in ('int, int, int, int','int, int, bool, int'):
    for lp in ('for (int i = 0; i < p->m_54; i++) { if (p->m_56[i] >= 0) { fn_00a8e368(p->m_56[i], 3, 0, 0); fn_00a88434(p->m_56[i]); } }','for (int i = 0; i < p->m_54; i++) { int c = p->m_56[i]; if (c >= 0) { fn_00a8e368(c, 3, 0, 0); fn_00a88434(p->m_56[i]); } }','s16* c = p->m_56; for (int i = 0; i < p->m_54; i++, c++) { if (*c >= 0) { fn_00a8e368(*c, 3, 0, 0); fn_00a88434(*c); } }'):
     for un in ('p->m_12 = 0; rm(p);','rm(p); p->m_12 = 0;','Ln* n = p->n; p->m_12 = 0; if (p != n) { n->p = p->p; p->p->n = n; p->p = p; p->n = p; }'):
      h=LN+ad+'struct Po : Ln { int m_8, m_12; int z0; char m_20[32]; s16 m_52; %s m_54; char z55; s16 m_56[1]; }; struct Gp { char z[44]; Ln m_44; }; %s\nextern "C" { void fn_00a83570(void*); void fn_00a8e368(%s); void fn_00a88434(int); void fn_00a94c20(int); }\n'%(m54,'Gp g_01534c14_ = {{1}};' if gd else 'extern "C" { extern Gp g_01534c14_; }',sp)
      O.append((h,'fn_00a83570(p->m_20); '+lp+' if (p->m_52 >= 0) fn_00a94c20(p->m_52); '+un+' ad(&g_01534c14_.m_44, p);'))
G('00a83f98','Po* p','P2Po',O,w=1200)
