import os,re,itertools
t=open(os.environ['S']+'/u2/g4.py').read()
t=t.replace('int fn_00bcdc20(char*, const char*, ...)','int fn_00bcdc20(char*, u32, const char*, ...)').replace('fn_00bcdc20(b, "','fn_00bcdc20(b, n, "')
i=t.index("O=[]\nfor rt in")
exec(t[:i])
O=[]
for n,m,k in itertools.product(['int n = a.h->m_24; '],['a.b = d; void* m = q->m_0; ','void* m = q->m_0; a.b = d; '],['u32 k = a.h->m_16; if (n > 1) k /= n; ','u32 k = n > 1 ? a.h->m_16 / n : a.h->m_16; ','u32 k; if (n > 1) k = a.h->m_16 / n; else k = a.h->m_16; ']):
  for lp in ['for (int i = 0; i < n; i++) { if (a.h->m_20(m, c) == 0) return 0; if (a.h->m_12(a.h->m_8, a.b) == 0) { g_013547f4_.m_24(&a); return 0; } c += k; } return 1;','for (int i = 0; i < n; i++, c += k) { if (a.h->m_20(m, c) == 0) return 0; if (a.h->m_12(a.h->m_8, a.b) == 0) { g_013547f4_.m_24(&a); return 0; } } return 1;',
     'for (int i = 0; i < n; i++) { if (!a.h->m_20(m, c)) return 0; c += k; if (!a.h->m_12(a.h->m_8, a.b)) { g_013547f4_.m_24(&a); return 0; } } return 1;']:
   for dd in ['char* d = (char*)__builtin_alloca(g_013547f4_.m_8(&a)); if (q == 0) return 0; char* c = d; ','char* d = (char*)__builtin_alloca(g_013547f4_.m_8(&a)); char* c = d; if (q == 0) return 0; ']:
    O.append(dd+n+m+k+lp); O.append(dd+m+n+k+lp)
E('00a654c8','Xx* q, Ar a','P2Xx2Ar',O,'bool')
H='''struct Ds { u32 m_0, m_4; }; struct Bs { void* p; u32 n; }; typedef void (*Cb)(u32, void*); typedef void (*Cd)(u32, u32, Bs*, void*);
extern "C" { int fn_00a76d30(Ds*, u32*); int fn_00a76db4(Ds*, int, u32*, u32*, Bs*, u32*); }
'''
O=[]
for dc in ['u32 h, x, y, z; Bs s; ','Bs s; u32 z, y, x, h; ']:
  for al in ['z = 0; s.p = __builtin_alloca(p->m_4); ','s.p = __builtin_alloca(p->m_4); z = 0; ']:
    for l in ['int r = fn_00a76d30(p, &h); if (r == -1) return r; a(h, u); do { s.n = p->m_4; r = fn_00a76db4(p, r, &x, &y, &s, &z); if (r == -1) return r; b(y, x, &s, u); } while (z == 0); c(h, u); return r;']:
      O.append(dc+'if (p == 0 || a == 0 || b == 0 || c == 0) return -1; '+al+l)
E('00a76158','Ds* p, Cb a, Cd b, Cb c, void* u','P2DsPFvjPvEPFvjjP2BsS1_ES3_S1_',O,'int')
H='''typedef void (*Cb)(void*, int, int); struct Sl { void* m_0; u32 a; int m_8; u32 b[11]; Cb m_56; u32 c; } __attribute__((aligned(8))); struct El { u32 m_0; void* m_4; void* m_8; char z[48]; u8 m_60, m_61; char y[10]; }; struct Gt { u32 a; El* m_4; int m_8, m_12; }; extern Gt g_0153d1c0_;
extern "C" { void fn_00aae83c(void*); int fn_00aaf2ac(void*, int); Sl* fn_00aaf228(void*, int, int); void fn_00aae880(void*); void* fn_00bc80a0(void*, int, u32); }
'''
O=[]
for sz in ['sizeof(int) * (g->m_8 * 2 * g->m_12)','g->m_8 * 2 * g->m_12 * 4']:
  for st in ['b[c] = q->m_8; a[c] = q->m_56; c++; ','a[c] = q->m_56; b[c] = q->m_8; c++; ']:
    for z in ['fn_00bc80a0(q, 0, 64);','__builtin_memset(q, 0, 64);']:
      O.append('Gt* g = &g_0153d1c0_; Cb* a = (Cb*)__builtin_alloca(SZ); int* b = (int*)__builtin_alloca(SZ); int c = 0; for (int i = 0; i < g->m_8; i++) { El* e = &g->m_4[i]; fn_00aae83c(e->m_4); if (e->m_8 == id) { e->m_61 = 1; e->m_60 = 0; } for (int j = 0; j < 2; j++) { int n = fn_00aaf2ac(e->m_4, j); for (int k = 0; k < n; k++) { Sl* q = fn_00aaf228(e->m_4, j, k); if (q->m_0 == id) { '.replace('SZ',sz)+st+z+' } } } fn_00aae880(e->m_4); } for (int i = 0; i < c; i++) a[i](id, b[i], -1);')
E('00ab0ad0','void* id','Pv',O)
