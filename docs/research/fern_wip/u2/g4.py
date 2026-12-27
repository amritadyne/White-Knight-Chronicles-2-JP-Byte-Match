import os,re,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
def E(a,sig,m,bodies,rt='void'): go(a,[H+rt+' f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies])
H='''struct Pt { u32 m_0; char s[1]; const char* c() const { return s[0] ? s : 0; } }; struct Fs { char z[284]; void* m_284; Pt p; };
extern "C" { u32 fn_00bc8710(const char*); int fn_00bcdc20(char*, const char*, ...); void* fn_00ad2c94(void*, const void*, const char*, u32, void**); int fn_00aca6b4(void*, long long); int fn_00adea8c(const char*, ...); }
'''
O=[]
for n in ['u32 n = fn_00bc8710(p->p.c()) + 2 + fn_00bc8710(s); ','u32 n = fn_00bc8710(p->p.c()) + 1 + fn_00bc8710(s) + 1; ']:
  for e in ['if (e) { fn_00adea8c("FIOS openCacheFile(\'%s\') failed, err = %d\\n", b, e); return 0; } return h;','if (e != 0) { fn_00adea8c("FIOS openCacheFile(\'%s\') failed, err = %d\\n", b, e); h = 0; } return h;']:
   for q in ['','Pt* t = &p->p; ']:
    O.append((q+n+'char* b = (char*)__builtin_alloca(n); fn_00bcdc20(b, "%s/%s", p->p.c(), s); void* h = 0; int e = fn_00aca6b4(fn_00ad2c94(p->m_284, 0, b, 11, &h), 0); '+e).replace('p->p.c()','t->c()' if q else 'p->p.c()'))
E('00ab7cd8','Fs* p, const char* s','P2FsPKc',O,'void*')
H='''struct Hh { u32 z[2]; void* m_8; int (*m_12)(void*, void*); u32 m_16; int (*m_20)(void*, void*); u32 m_24; }; struct Ar { Hh* h; void* b; }; struct Xx { void* m_0; };
struct T3 { u32 z[2]; u32 (*m_8)(Ar*); u32 y[3]; void (*m_24)(Ar*); }; extern const T3 g_013547f4_;
'''
O=[]
for rt in ['bool']:
 for sz in ['u32 n = a.h->m_24; u32 k = a.h->m_16; if (n > 1) k /= n; ','u32 n = a.h->m_24; u32 k = n > 1 ? a.h->m_16 / n : a.h->m_16; ','int n = a.h->m_24; u32 k = a.h->m_16; if ((u32)n > 1) k /= n; ']:
  for lp in ['for (int i = 0; i < (int)n; ) { if (a.h->m_20(m, d) == 0) return 0; i++; d += k; if (a.h->m_12(a.h->m_8, a.b) == 0) { g_013547f4_.m_24(&a); return 0; } } return 1;',
             'for (int i = 0; i < (int)n; i++) { if (a.h->m_20(m, d) == 0) return 0; if (a.h->m_12(a.h->m_8, a.b) == 0) { g_013547f4_.m_24(&a); return 0; } d += k; } return 1;',
             'for (int i = 0; i < (int)n; i++, d += k) { if (a.h->m_20(m, d) == 0) return 0; if (a.h->m_12(a.h->m_8, a.b) == 0) { g_013547f4_.m_24(&a); return 0; } } return 1;']:
   for g in ['if (q == 0) return 0; ']:
    O.append('char* d = (char*)__builtin_alloca(g_013547f4_.m_8(&a)); '+g+'void* m = q->m_0; a.b = d; '+sz+lp)
E('00a654c8','Xx* q, Ar a','P2Xx2Ar',O,'bool')
