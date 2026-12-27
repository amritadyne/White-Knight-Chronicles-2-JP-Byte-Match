exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/y13.py').read(); exec(t[t.index("SN='''"):t.index("H=SN")])
LL='''struct Sg { int m_0; Ls m_4; int m_12; int m_16; Ls m_20; int m_28, m_32; char* m_36; int m_40; int m_44, m_48; struct { int a, b; } m_52[32]; };
struct Se { int a, b; char z[248]; int c, d; };
'''
RM='''static inline void rm(Ls* a) { Ls* n = a->n; if (n == a) return; n->p = a->p; a->p->n = n; a->n = a; a->p = a; }
static inline void ad(Ls* a, Ls* h) { a->p = h; Ls* n = h->n; a->n = n; n->p = a; a->p->n = a; }
'''
q='if (s->m_293 & 1) { if (k) { if (s->m_296->m_24) s->m_296->m_24(s, 1); } if (s->m_296->m_4) s->m_296->m_4(s); }'
O=[]
SN2=SN.replace('(*m_24)(void*)','(*m_24)(void*, int)')
for g in ('Sg g_01538b14_;\n','extern "C" { extern Sg g_01538b14_; }\n','extern "C" { extern Sg g_01538b14_[]; }\n'):
 for ad in ('ad(&s->l, &g_01538b14_.m_20);','Sg* g = &g_01538b14_; ad(&s->l, &g->m_20);'):
  if '[]' in g: ad=ad.replace('&g_01538b14_;','g_01538b14_;').replace('g_01538b14_.','g_01538b14_[0].')
  O.append((SN2+LL+RM+g,q+' if (s->m_18 >= 0) fn_00a94c20(s->m_18); if (s->m_34 >= 0) fn_00a7a920(s->m_34); s->m_12 = 0; fn_00a92520(); rm(&s->l); %s fn_00a91634();'%ad))
G('00aa032c','Sn* s, int k','P2Sni',O,w=700)
O=[]
for g in ('extern "C" { extern Sg g_01538b14_; }\n','Sg g_01538b14_;\n'):
 X=SN2+LL+g+'extern "C" { void fn_00bc80a0(void*, int, u32); void fn_00aa5bb0(u32, const char*, int*, int); int fn_00aa6780(int, int); void fn_00aa4abc(Ls*, char*, int, int); }\n'
 X=X.replace('Ls m_20; int m_28','Ls m_20; int m_28')
 for lp in ('for (int i = 0; i < 32; i++) { Se* e = (Se*)&g_01538b14_.m_52[i]; e->d = n - 1; e->b = 4096; e->a = 4096; e->c = 0; }','for (int i = 0; i < 32; i++) { Se* e = (Se*)&g_01538b14_.m_52[i]; e->d = n - 1; e->a = 4096; e->b = 4096; e->c = 0; }',
  'for (int i = 0; i < 32; i++) { Se* e = (Se*)&g_01538b14_.m_52[i]; e->a = 4096; e->b = 4096; e->c = 0; e->d = n - 1; }'):
  for ls in ('g_01538b14_.m_4.n = &g_01538b14_.m_4; g_01538b14_.m_4.p = &g_01538b14_.m_4; g_01538b14_.m_12 = -1; g_01538b14_.m_16 = 0; g_01538b14_.m_20.n = &g_01538b14_.m_20; g_01538b14_.m_20.p = &g_01538b14_.m_20; g_01538b14_.m_28 = -1; g_01538b14_.m_32 = 0;','g_01538b14_.m_4.p = &g_01538b14_.m_4; g_01538b14_.m_4.n = &g_01538b14_.m_4; g_01538b14_.m_12 = -1; g_01538b14_.m_16 = 0; g_01538b14_.m_20.n = &g_01538b14_.m_20; g_01538b14_.m_20.p = &g_01538b14_.m_20; g_01538b14_.m_28 = -1; g_01538b14_.m_32 = 0;',):
   for P0 in ('g_01538b14_.m_44 = 4096; g_01538b14_.m_48 = 4096; ','g_01538b14_.m_44 = g_01538b14_.m_48 = 4096; ','g_01538b14_.m_48 = 4096; g_01538b14_.m_44 = 4096; '): O.append((X,'fn_00bc80a0(&g_01538b14_, 0, 700); int n; fn_00aa5bb0(cfg, "sgx-snd-nslot", &n, 128); %s g_01538b14_.m_40 = n; int p = fn_00aa6780(n * 576, 1); g_01538b14_.m_36 = (char*)p; if (!p) return 0; %s fn_00aa4abc(&g_01538b14_.m_20, (char*)p, g_01538b14_.m_40, 576); g_01538b14_.m_0 = 1; return 1;'%(P0+lp,ls)))
G('00aa0cf8','u32 cfg','j',O,'int',w=700)

H=''
T='extern "C" { extern int g_0141c3d0_[]; struct Nm { int z; const char* s; }; extern const char* g_01354990_[]; void fn_00ab5b60(const char*, ...); }\ntypedef long long s64; typedef unsigned long long u64; struct Hd { int z; int m_4; }; struct Rq { char op, st, a, b; Hd* m_4; Hd* m_8; int m_12; u32 m_16; u32 m_20; u64 m_24; int m_32; char m_36, m_37; };\n'
O=[]
for x in ('(u32)(r->m_24 >> 31), (int)(r->m_24 & 0x7fffffff)','(u32)(r->m_24 >> 31), (u32)(r->m_24 & 0x7fffffff)'):
 for y in ('r->m_36 ? "R" : "-", r->m_37 ? "A" : "-"',):
  O.append((T,'if (g_0141c3d0_[0] & 8) fn_00ab5b60("%%s%%s D%%d,Q%%d,P%%d,R%%d(%%s(%%d,%%d,%%X) %%X,%%d(x2G)+%%d,%%d %%s%%s)\\n", g_01354990_[0], nm, r->op, r->st, r->a, r->b, r->m_16, r->m_4 ? r->m_4->m_4 : -1, r->m_8 ? r->m_8->m_4 : -1, r->m_12, r->m_20, %s, r->m_32, %s);'%(x,y)))
G('00aacdf8','const char* nm, Rq* r','PKcP2Rq',O,w=900)
