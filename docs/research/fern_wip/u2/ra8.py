import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
struct Pp; extern "C" { void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct Tn { char z[36]; Tn(Pp* p); static void* operator new(__SIZE_TYPE__ n) TH { return fn_00b2e000(n); } static void operator delete(void* p, __SIZE_TYPE__ n) { fn_00b2dfdc(p, n); } }; struct Hh { PT p; };
static inline Tn* mk(Pp* p) { return new Tn(p); }
static inline Tn* mq(Pp* p) { if (!p) return 0; return new Tn(p); }
static inline Tn* ms(Pp* p) { Tn* r = 0; if (p) r = new Tn(p); return r; }
'''
V=[]
B=['Pp* p = (Pp*)h->p; Tn* r = 0; if (!p) return r; r = new Tn(p); return r;','Pp* p = (Pp*)h->p; Tn* r = 0; if (!p) return r; return new Tn(p);','Pp* p = (Pp*)h->p; Tn* r = 0; if (!p) goto e; r = new Tn(p); e: return r;','return mq((Pp*)h->p);','return ms((Pp*)h->p);','Tn* r = mq((Pp*)h->p); return r;','Pp* p = (Pp*)h->p; Tn* r = 0; if (p != 0) { r = mk(p); return r; } return r;','Pp* p = (Pp*)h->p; Tn* r = 0; switch ((u32)p) { case 0: break; default: r = new Tn(p); } return r;','Tn* r = 0; if (h->p == 0) return r; r = new Tn((Pp*)h->p); return r;','Pp* p = (Pp*)h->p; if (p == 0) return 0; Tn* r = new Tn(p); return r;','Tn* r = 0; Pp* p = (Pp*)h->p; if ((int)p != 0) r = new Tn(p); return r;']
for pt in ('Pp*','u32','int','void*'):
 for b in B:
  for sg,mg in (('void* t, Hh* h','PvP2Hh'),('Hh* t, Hh* h','P2HhS0_')):
   for rt in ('Tn*','void*'):
    for th in ('','throw()'):
     V.append(h.replace('PT p',pt+' p').replace(' TH ',' '+th+' ')+'%s f(%s) { %s }\n// as ._Z1f%s ADDR\n'%(rt,sg,b,mg))
V+= [v.replace('(!p)','(__builtin_expect(!p, 1))').replace('(p)','(__builtin_expect(p != 0, 0))') for v in V[:44]]
for a in ('00b63f0c','00b63fa8'): go(a,[v.replace('ADDR',a) for v in V])
