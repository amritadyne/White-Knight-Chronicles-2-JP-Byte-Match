exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
h='struct Pz { u16 m_0, m_2, m_4, m_6; }; struct Xz { u32 z[2]; u32 m_8; }; struct Qz { u16 m_0; u16 m_2; u16 m_4; u8 m_6, m_7; TT m_8; }; extern "C" { RR fn_00b895b0(u32); u32 fn_00b89588(u32); TB }\n'
for r in ('u8','u32'):
 for tt in ('u32','void*'):
  for tb in ('extern const u8 g_011be3a0_[];','extern const char g_011be3a0_[];','struct Te { u8 v; }; extern const Te g_011be3a0_[];'):
   ix='g_011be3a0_[p->m_2]'+('.v' if 'Te' in tb else '')
   for o in itertools.permutations(('q->m_2 = 0;','q->m_6 = %s;'%ix,'q->m_8 = (%s)(z + w);'%tt)):
    for pre in ('u32 z = fn_00b89588(x->m_8); u32 w = p->m_6; ','u16 k = p->m_2; u32 z = fn_00b89588(x->m_8); u32 w = p->m_6; ','u32 z = fn_00b89588(x->m_8); u16 w = p->m_6; ','u32 z = fn_00b89588(x->m_8); u32 kk = p->m_2; u32 w = p->m_6; '):
     oo=' '.join(o)
     if 'kk' in pre: oo=oo.replace('[p->m_2]','[kk]')
     if 'u16 k ' in pre: pre='u32 z = fn_00b89588(x->m_8); u8 kv = %s; u32 w = p->m_6; '%ix; oo=oo.replace('= '+ix,'= kv')
     O.append((h.replace('RR',r).replace('TT',tt).replace('TB',tb),'q->m_7 = fn_00b895b0(x->m_8); '+pre+oo))
A('00b49c4c','Pz* p, Xz* x, Qz* q','P2PzP2XzP2Qz',O,'void',500)
O=[]
h='''struct Dv { char z[92]; char* m_92; char* m_96; char* m_100; };
extern "C" { void fn_00b79c10(Dv*, u32, u32); void fn_00b82fa0(char*); struct Os; extern Os g_01552ac0_; Os* fn_00c61740(Os*, const char*); void fn_00c6b7a8(Os*); }
struct Rn { u32 m_0; Dv* m_4; char z[992]; int m_1000; u32 m_1004[8][32]; };
'''
E='fn_00c6b7a8(fn_00c61740(fn_00c61740(&g_01552ac0_, "[me] meRenderEngine::PopRenderState error : "), "stack under flow"));'
for d in ('r->m_1000--; if (r->m_1000 < 0) { %s }'%E,'if (--r->m_1000 < 0) %s'%E,'r->m_1000 -= 1; if (r->m_1000 < 0) { %s }'%E):
 for lp in ('for (u64 i = 0; i < 32; i++) fn_00b79c10(v, i, IX);','for (u64 i = 0; i != 32; i++) fn_00b79c10(v, (u32)i, IX);','for (u32 i = 0; i < 32; i++) fn_00b79c10(v, i, IX);','for (long i = 0; i < 32; i++) fn_00b79c10(v, i, IX);','for (int i = 0; i < 32; i++) fn_00b79c10(v, i, IX);'):
  for ix in ('r->m_1004[r->m_1000][i]','r->m_1004[0][r->m_1000 * 32 + i]','r->m_1004[0][r->m_1000 * 32 + (u32)i]','r->m_1004[0][r->m_1000 * 32 + (int)i]','((u32*)r->m_1004)[r->m_1000 * 32 + (u32)i]'):
   O.append((h,d+' Dv* v = r->m_4; '+lp.replace('IX',ix)+' fn_00b82fa0(v->m_100 + 24);'))
A('00b59ccc','Rn* r','P2Rn',O,'void',800)
O=[]
h='''struct Do { char z[16]; void* m_16; }; struct Dv { char z[92]; char* m_92; };
extern "C" { void fn_00b84d8c(void*, void**); void fn_00b78d88(Dv*, void*); void fn_00b8313c(char*); void fn_00b2decc(Do*); void fn_00b2df78(Do*); }
struct Rp { Do* p; Rp& operator=(const Rp& o) { if (this != &o) { BD } return *this; } };
struct Tt { u32 m_0; Dv* m_4; char z[24]; Rp m_32; };
'''
for bd in ('if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p);','if (p) fn_00b2decc(p); p = 0; p = o.p; if (p) fn_00b2df78(p);'):
 for b in ('Dv* d = t->m_4; void* q = 0; if (r.p) fn_00b84d8c(r.p->m_16, &q); fn_00b78d88(d, q); fn_00b8313c(d->m_92 + 104); t->m_32 = r;','void* q = 0; Dv* d = t->m_4; if (r.p) fn_00b84d8c(r.p->m_16, &q); fn_00b78d88(d, q); fn_00b8313c(d->m_92 + 104); t->m_32 = r;','void* q; q = 0; const Rp* w = &r; Dv* d = t->m_4; if (w->p) fn_00b84d8c(w->p->m_16, &q); fn_00b78d88(d, q); fn_00b8313c(d->m_92 + 104); t->m_32 = *w;'):
  O.append((h.replace('BD',bd),b))
A('00b58fe0','Tt* t, const Rp& r','P2TtRK2Rp',O,'void',800)
