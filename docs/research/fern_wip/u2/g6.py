import os,re,itertools
t=open(os.environ['S']+'/u2/g5.py').read()
i=t.index("O=[]\nfor n,m,k in"); j=t.index("H='''struct Ds"); 
exec(t[:i].replace('exec(t[:i])','exec(t[:t.index("O=[]\\nfor n in")])'))
O=[]
pre='u32 n = fn_00bc8710(p->p.c()) + 2 + fn_00bc8710(s); char* b = (char*)__builtin_alloca(n); fn_00bcdc20(b, n, "%s/%s", p->p.c(), s); void* h = 0; int e = fn_00aca6b4(fn_00ad2c94(p->m_284, 0, b, 11, &h), 0); '
pr='fn_00adea8c("FIOS openCacheFile(\'%s\') failed, err = %d\\n", b, e); '
for x in ['if (__builtin_expect(e != 0, 0)) { '+pr+'return 0; } return h;','if (e == 0) return h; '+pr+'return 0;','if (e == 0) { return h; } else { '+pr+'return 0; }','if (e < 0 || e > 0) { '+pr+'return 0; } return h;','if (__builtin_expect(e == 0, 1)) return h; '+pr+'return 0;']: O.append(pre+x)
E('00ab7cd8','Fs* p, const char* s','P2FsPKc',O,'void*')
E('00ab7cd8','Fs* p, const char* s','P2FsPKc',[o.replace('return h;','return (int)h;') for o in O],'int')
exec(t[j:t.index("O=[]\nfor dc in")])
O=[]
for q in itertools.permutations('hxyz'):
    O.append('Bs s; u32 %s; if (p == 0 || a == 0 || b == 0 || c == 0) return -1; z = 0; s.p = __builtin_alloca(p->m_4); int r = fn_00a76d30(p, &h); if (r == -1) return r; a(h, u); do { s.n = p->m_4; r = fn_00a76db4(p, r, &x, &y, &s, &z); if (r == -1) return r; b(y, x, &s, u); } while (z == 0); c(h, u); return r;'%', '.join(q))
E('00a76158','Ds* p, Cb a, Cd b, Cb c, void* u','P2DsPFvjPvEPFvjjP2BsS1_ES3_S1_',O,'int')
k=t.index("H='''typedef void (*Cb)(void*"); exec(t[k:t.index("O=[]\nfor sz in")])
O=[]
for d0,s1 in itertools.product(['int t = g->m_8 * 2 * g->m_12; ','int t = 2 * g->m_8; t *= g->m_12; ','u32 t = g->m_8 * 2 * g->m_12; ','int t = (g->m_8 * 2) * g->m_12; t = t * 4; ','int t = g->m_8 * 2 * g->m_12 * 4; ','u32 w = 2; int t = g->m_8 * w * g->m_12 * 4; ','#'],['sizeof(int) * t','t * 4','t']):
    if d0=='#': d0=''; s1={'sizeof(int) * t':'sizeof(int) * (g->m_8 << 1) * g->m_12','t * 4':'(g->m_8 << 1) * g->m_12 * 4','t':'((g->m_8 << 1) * g->m_12) << 2'}[s1]
    elif ('* 4' in d0)!=(s1=='t'): continue
    O.append('Gt* g = &g_0153d1c0_; '+d0+('Cb* a = (Cb*)__builtin_alloca(SZ); int* b = (int*)__builtin_alloca(SZ); int c = 0; for (int i = 0; i < g->m_8; i++) { El* e = &g->m_4[i]; fn_00aae83c(e->m_4); if (e->m_8 == id) { e->m_61 = 1; e->m_60 = 0; } for (int j = 0; j < 2; j++) { int n = fn_00aaf2ac(e->m_4, j); for (int k = 0; k < n; k++) { Sl* q = fn_00aaf228(e->m_4, j, k); if (q->m_0 == id) { a[c] = q->m_56; b[c] = q->m_8; c++; __builtin_memset(q, 0, 64);  } } } fn_00aae880(e->m_4); } for (int i = 0; i < c; i++) a[i](id, b[i], -1);').replace('SZ',s1))
E('00ab0ad0','void* id','Pv',O)
