exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
AV='#include <altivec.h>\ntypedef vector float V4;\n'
O=[]
h='struct Pp; extern "C" { void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }\nstruct Tn { char z[36]; Tn(Pp* p); static void* operator new(__SIZE_TYPE__ n) TH { return fn_00b2e000(n); } static void operator delete(void* p, __SIZE_TYPE__ n) { fn_00b2dfdc(p, n); } }; struct Hh { Pp* p; };\n'
for b in ('return h->p ? new Tn(h->p) : 0;','if (!h->p) return 0; return new Tn(h->p);','Tn* r = 0; if (h->p) r = new Tn(h->p); return r;','Pp* p = h->p; if (!p) return 0; return new Tn(p);','Pp* p = h->p; Tn* r = 0; if (p) r = new Tn(p); return r;','Tn* r = 0; if (Pp* p = h->p) r = new Tn(p); return r;'):
  for th in ('','throw()'):
   for sg in ('void* t, Hh* h',): O.append((h.replace('TH',th),b))
A('00b63f0c',sg,'PvP2Hh',O,'Tn*',500); A('00b63fa8',sg,'PvP2Hh',O,'Tn*',500)
M='struct M44 { V4 a, b, c, d; %s };\n'
MC=['','M44& operator=(const M44& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; a = x; b = y; c = z; d = w; return *this; }','M44& operator=(const M44& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; }']
O=[]
for m in MC:
 h=AV+M%m+'struct Bn { char z[32]; M44 m; }; struct En { Bn* p; u32 i; }; struct Tb { char z[20]; M44* m_20; }; struct Tt { u32 z[2]; Tb* m_8; u32 y; u32 m_16; u32 m_20; En* m_24; };\n'
 for lp in ('for (En* e = t->m_24, *n = t->m_24 + t->m_20; e != n; e++) e->p->m = B[e->i];','En* e = t->m_24; En* n = e + t->m_20; for (; e != n; ++e) e->p->m = B[e->i];'):
  for p,bb in (('const M44* b = t->m_8->m_20; ','b'),('','t->m_8->m_20')): 
    O.append((h,p+lp.replace('B[',bb+'['))); O.append((h,lp.split(' for (;')[0]+' '+p+'for (;'+lp.split('for (;')[1].replace('B[',bb+'[') if ' for (;' in lp else lp.replace('B[','t->m_8->m_20[')))
A('00b661f8','Tt* t','P2Tt',O,'void',500)
O=[]
VT=lambda n:' '.join('virtual void v%d();'%i for i in range(n))
for m in MC:
 h=AV+M%m+'struct Nn { %s virtual void upd(); }; struct Tt { char z[96]; M44 a, b; u32 c, n; Nn** d; };\n'%VT(8)
 for lp in ('for (Nn** e = t->d, **n = t->d + t->n; e != n; e++) (*e)->upd();','Nn** e = t->d; Nn** n = e + t->n; for (; e != n; ++e) (*e)->upd();','Nn** e = t->d; Nn** n = e + t->n; while (e != n) (*e++)->upd();','Nn** e = t->d; Nn** n = e + t->n; while (e != n) { Nn* q = *e++; q->upd(); }'):
  O.append((h,'t->b = t->a; '+lp))
A('00b69ab8','Tt* t','P2Tt',O,'void',600)
O=[]
h='extern "C" int fn_00bc97a0(const char*, const char*);\nstruct Nn { %s virtual Nn* fd(const char* s); }; struct Vv { u32 c, n; Nn** d; }; struct Tt : Nn { u32 z[2]; const char* m_12; char y[208]; Vv m_224; };\n'%VT(9)
h=h.replace('u32 z[2]; const','u32 z[2]; const')
EQ=['static inline bool eq(const char* a, const char* b) { if (!a) return !b; if (!b) return false; return fn_00bc97a0(a, b) == 0; }\n','static inline bool eq(const char* a, const char* b) { if (a) return b && fn_00bc97a0(a, b) == 0; return !b; }\n','static inline bool eq(const char* a, const char* b) { if (a) { if (b) return fn_00bc97a0(a, b) == 0; return false; } return b == 0; }\n','static inline bool eq(const char* a, const char* b) { return a ? (b ? fn_00bc97a0(a, b) == 0 : false) : b == 0; }\n']
for e in EQ:
 for lp in ('for (Nn** e = t->m_224.d, **n = t->m_224.d + t->m_224.n; e != n; e++) { Nn* r = (*e)->fd(s); if (r) return r; } return 0;','Nn* r = 0; Nn** e = t->m_224.d; Nn** n = e + t->m_224.n; while (e != n) { r = (*e++)->fd(s); if (r) break; } return r;','Nn* r = 0; Nn** e = t->m_224.d; Nn** n = e + t->m_224.n; for (; e != n; e++) { r = (*e)->fd(s); if (r) break; } return r;','Nn* r = 0; Nn** e = t->m_224.d; Nn** n = e + t->m_224.n; while (!r && e != n) { r = (*e++)->fd(s); } return r;','Nn* r = 0; for (Nn** e = t->m_224.d, **n = t->m_224.d + t->m_224.n; e != n && !r; ++e) r = (*e)->fd(s); return r;'):
  O.append((h+e,'if (eq(t->m_12, s)) return t; '+lp))
A('00b69814','Tt* t, const char* s','P2TtPKc',O,'Nn*',700)
O=[]
for m in MC:
 h=AV+M%m+'struct Sv { char z[1936]; u8 m_2656; char y[19]; u8 m_2676; }; struct Dx { char z[720]; char s[2880]; M44 m_3600; }; struct Sw { char z[2656]; u8 m_2656; char y[19]; u8 m_2676; }; struct Kv { u32 m_0; const M44* m_4; };\n'
 for b in itertools.permutations(('d->m_3600 = *k->m_4;','((Sw*)d->s)->m_2676 = 1;','((Sw*)d->s)->m_2656 = 1;')): O.append((h,' '.join(b)))
A('00b426f8','Dx* d, void*, const Kv* k','P2DxPvPK2Kv',O,'void',500)
