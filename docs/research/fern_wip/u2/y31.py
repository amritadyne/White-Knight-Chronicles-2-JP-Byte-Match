exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
BS='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\nstatic inline int bs(int r) { return ((r >> 24) & 0xff) | ((r >> 8) & 0xff00) | ((r << 8) & 0xff0000) | (r << 24); }\n'
BS2=BS.replace('(r << 24); }','(r << 24); }\nstatic inline int b2(int r) { return (r << 24) | ((r << 8) & 0xff0000) | ((r >> 24) & 0xff) | ((r >> 8) & 0xff00); }\n')
H=BS2+'struct Wv { char b[56]; }; struct Bk { char z[36]; Wv* m_36; int m_40, m_44, m_48; char z1[88]; char m_140[4]; }; struct Dm { char z[16]; int m_16; char z2[40]; }; extern "C" { Bk* fn_00a93b0c(int, const char*); extern Dm g_0141b654_; }\n'
O=[]
A='Bk* b = fn_00a93b0c(id, "FindWave"); if (!b) return 0; '
for f in ('le','bs','b2'):
 for x in ('u32 k = n + 1000; if (w) *w = b->m_140; if (k <= 64) { g_0141b654_.m_16 = %s(k); return (Wv*)&g_0141b654_; } '%f,'if (w) *w = b->m_140; if ((u32)(n + 1000) <= 64) { g_0141b654_.m_16 = %s(n + 1000); return (Wv*)&g_0141b654_; } '%f,'int k = n + 1000; int e = %s(k); if (w) *w = b->m_140; if ((u32)k <= 64) { g_0141b654_.m_16 = e; return (Wv*)&g_0141b654_; } '%f):
  for y in ('if (!b->m_36 || n < 0 || n >= b->m_48) return 0; return (Wv*)((u32)b->m_36 + 8 + n * 56);','if (b->m_36 && n >= 0 && n < b->m_48) return (Wv*)((char*)b->m_36 + 8) + n; return 0;'):
   O.append(A+x+y)
G('00a95398','int id, int n, char** w','iiPPc',O,'Wv*',w=700)
H=DL.replace('g_0143156c_','g_01431570_')+'''struct Ls { Ls *n, *p; }; struct Hd { Ls l; int m_8; int m_12; }; struct Sl { Ls l; int m_8, m_12; int m_16; Hd m_20; int m_36, m_40, m_44; }; struct Sm { int m_0; Ls m_4; int z[3]; Sl* m_24; }; extern "C" { extern Sm g_01538acc_; }
static inline void rm(Ls* a) { Ls* n = a->n; if (n == a) return; n->p = a->p; a->p->n = n; a->p = a; a->n = a; }
static inline void ad(Ls* a, Ls* h) { a->p = h; Ls* n = h->n; a->n = n; n->p = a; a->p->n = a; }
static inline void in(Hd* h) { h->l.p = h->l.n = &h->l; h->m_8 = -1; h->m_12 = 0; }
static inline void i2(Hd* h) { h->l.n = &h->l; h->l.p = &h->l; h->m_12 = 0; h->m_8 = -1; }
'''
e=EE('sgxseq.c',268,'empty sequence slot\\n').replace('g_0143156c_','g_01431570_').replace('& 1','& 2')
O=[]
for i in ('in','i2'):
 for m in ('s->m_12 = 1; s->m_16 = k; %s(&s->m_20); s->m_44 = 0; s->m_36 = 0; s->m_40 = 0;','%s(&s->m_20); s->m_12 = 1; s->m_16 = k; s->m_44 = 0; s->m_36 = 0; s->m_40 = 0;','%s(&s->m_20); s->m_12 = 1; s->m_16 = k; s->m_36 = 0; s->m_40 = 0; s->m_44 = 0;'):
  for a in ('ad(&s->l, &g_01538acc_.m_4);','Sm* g = &g_01538acc_; ad(&s->l, &g->m_4);'):
   for hh in (H,H.replace('extern Sm g_01538acc_;','')+'Sm g_01538acc_;\n'):
    O.append((hh,'Sl* s = g_01538acc_.m_24; if (s->m_8 < 0) { %s return -1; } %s rm(&s->l); %s return s->m_8;'%(e,m%i,a)))
G('00a9b758','int k','i',O,'int',w=900)
