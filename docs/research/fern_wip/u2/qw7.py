exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='''struct Dv { char z[92]; char* m_92; char* m_96; char* m_100; };
extern "C" { void fn_00b79c10(Dv*, u32, u32); void fn_00b82fa0(char*); struct Os; extern Os g_01552ac0_; Os* fn_00c61740(Os*, const char*); void fn_00c6b7a8(Os*); }
struct Rn { u32 m_0; Dv* m_4; char z[992]; int m_1000; u32 m_1004[8][32]; GG };
'''
E='fn_00c6b7a8(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PopRenderState error : "), "stack under flow"));'
GG=['u32 at(int d, int i) { return m_1004[d][i]; }','u32 at(int d, u64 i) const { return m_1004[d][i]; }','u32* at(int d) { return m_1004[d]; }','u32& at(int d, u32 i) { return m_1004[d][i]; }']
for gg,ix in zip(GG,('r->at(r->m_1000, i)','r->at(r->m_1000, i)','r->at(r->m_1000)[i]','r->at(r->m_1000, i)')):
 for d in ('if (--r->m_1000 < 0) %s'%E,'r->m_1000--; if (r->m_1000 < 0) %s'%E):
  for ity in ('u64','long'):
   for lp in ('Dv* v = r->m_4; for (T i = 0; i < 32; i++) fn_00b79c10(v, i, IX); fn_00b82fa0(v->m_100 + 24);','T i = 0; Dv* v = r->m_4; for (; i < 32; i++) fn_00b79c10(v, i, IX); fn_00b82fa0(v->m_100 + 24);','T i = 0; Dv* v = r->m_4; do { fn_00b79c10(v, i, IX); i++; } while (i != 32); fn_00b82fa0(v->m_100 + 24);'):
    for x in (ix,'r->m_1004[r->m_1000][i]'):
     O.append((h.replace('GG',gg),d+' '+lp.replace('IX',x).replace('T i',ity+' i')))
A('00b59ccc','Rn* r','P2Rn',O,'void',800)
O=[]
h='''struct Do { char z[16]; void* m_16; }; struct Dv { char z[92]; char* m_92; };
extern "C" { void fn_00b84d8c(void*, void**); void fn_00b78d88(Dv*, void*); void fn_00b8313c(char*); void fn_00b2decc(Do*); void fn_00b2df78(Do*); }
struct Rp { Do* p; Rp& operator=(const Rp& o) { BD return *this; } };
struct Tt { u32 m_0; Dv* m_4; char z[24]; Rp m_32; };
'''
for bd in itertools.product(('if (this == &o) return *this; ','if (this != &o) { ','if (&o != this) { '),('if (p) { fn_00b2decc(p); p = 0; } ',),('p = o.p; if (p) fn_00b2df78(p);','Do* n = o.p; p = n; if (n) fn_00b2df78(n);','if (o.p) fn_00b2df78(o.p); p = o.p;','p = o.p; if (o.p) fn_00b2df78(o.p);','Do* n = o.p; if (n) { p = n; fn_00b2df78(n); } else p = 0;','if ((p = o.p) != 0) fn_00b2df78(p);')):
 bb=''.join(bd)+(' }' if '{' in bd[0] else '')
 for b in ('Dv* d = t->m_4; void* q = 0; if (r.p) fn_00b84d8c(r.p->m_16, &q); fn_00b78d88(d, q); fn_00b8313c(d->m_92 + 104); t->m_32 = r;','Rp& w = t->m_32; Dv* d = t->m_4; void* q = 0; if (r.p) fn_00b84d8c(r.p->m_16, &q); fn_00b78d88(d, q); fn_00b8313c(d->m_92 + 104); w = r;'):
  O.append((h.replace('BD',bb),b))
A('00b58fe0','Tt* t, const Rp& r','P2TtRK2Rp',O,'void',800)
