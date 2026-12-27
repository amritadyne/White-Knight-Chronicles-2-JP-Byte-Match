src=open(__import__('os').environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
h='''#include "wkc2.h"
extern "C" { int fn_0105af08(void*, unsigned long long); int fn_0105af28(void*); void* fn_00bcdf30(u32, u32); }
static inline void CK(u8 b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct Mx { int m[6]; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } };
struct Lk { Mx* m; Lk(Mx* p) : m(p) { fn_0105af08(m, 0); } ~Lk() { fn_0105af28(m); } }; struct Lr { Mx& m; Lr(Mx& p) : m(p) { fn_0105af08(&m, 0); } ~Lr() { fn_0105af28(&m); } };
typedef void* (*Cb)(u32, u32);
struct G { u32 a, b, c, d; int x[2]; Mx m; bool ok; Cb cb; BODY };
extern G g __asm__("lbl_G");
'''
V=[]
UP=['b++; c += n; if (d < c) d = c;','b++; u32 k = c + n; c = k; if (k > d) d = k;','++b; c += n; d = d > c ? d : c;','b++; c += n; if (c > d) d = c;']
for up in UP:
 for l,ul in (('m.lk();','m.ul();'),('Lk l(&m);',''),('Lr l(m);',''),('Mx* q = &m; q->lk();','q->ul();'),('fn_0105af08(&m, 0);','fn_0105af28(&m);')):
  for how in (0,1,2,3):
   st='{ %s %s %s }'%(l,up,ul)
   if how==0: B='inline void cnt(u32 n) %s'%st; F='CK(g.ok); g.cnt(n); return g.cb ? g.cb(n, a) : fn_00bcdf30(a, n);'
   if how==1: B='inline void* al(u32 n, u32 al_) { CK(ok); %s return cb ? cb(n, al_) : fn_00bcdf30(al_, n); }'%st; F='return g.al(n, a);'
   if how==2: B='inline void cnt(u32 n) %s'%st; F='G* p = &g; CK(p->ok); p->cnt(n); return p->cb ? p->cb(n, a) : fn_00bcdf30(a, n);'
   if how==3: B='inline void* al(u32 n, u32 al_) { CK(ok); %s if (cb) return cb(n, al_); return fn_00bcdf30(al_, n); }'%st; F='G& p = g; return p.al(n, a);'
   for gd in ('extern G g __asm__("lbl_G");','extern G* const gp; extern G g __asm__("lbl_G"); inline G* gi() { return &g; }'):
    x=h.replace('BODY',B).replace('extern G g __asm__("lbl_G");',gd)
    if 'gi()' in gd: F=F.replace('g.','gi()->').replace('&g','gi()').replace('= g;','= *gi();')
    V.append(x+'void* f(u32 n, u32 a) { %s }\n// as ._Z1fjj 00b2e4dc\n'%F)
go('00b2e4dc',V)
