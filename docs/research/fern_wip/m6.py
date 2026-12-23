import fam; from fam import *
F.clear()
# 00b27f08 pool release
H='''extern "C" void fn_00b2ac1c(void*, u32);
struct Gs { int c; int b; }; extern Gs* gv_a;
static inline void fr(void* p, u32 n) { GG; fn_00b2e380(p, n); }
struct Mb { void* p; u32 n; void clr() { if (p) { fr(p, n); p = 0; } } ~Mb() { if (p) fr(p, n); } };
struct El { int a, b; void* p; u32 n; int w[8]; ~El() { if (p) fr(p, n); } };
struct Ky { u16 i; u16 g; };
struct Nd { u8 st; u8 fl; u16 g; Ar<El> a; void* p; u32 n; int id; int w[3]; NDM };
struct Pl { int a, b; char x[768]; Nd e[128]; u16 c; u16 fl[128]; u8 z; Nd* at(Ky k) { Nd* r = 0; if (k.i <= 127) r = &e[k.i]; return r; } PLM };
'''
G=['gv_a->b -= n; gv_a->c--','Gs* g = gv_a; g->c--; g->b -= n','Gs* g = gv_a; g->b -= n; g->c--']
N={'a':'void rs() { st = 0; g = 0; id = -1; if (p) { fr(p, n); p = 0; } CLR }'}
C={'0':'for (u32 i = 0; i < a.n; i++) a.d[i].~El(); a.n = 0;','1':'a.cl();'}
P='void put(u16 k) { if (k == 0xffff) return; if (c == 0) __asm__ volatile ("tw 31,1,1"); PT }'
PT=['c--; fl[c] = k;','fl[--c] = k;','int q = c - 1; c = q; fl[q] = k;']
B=['''void f(Pl** h, Ky* k) { Pl* p = *h; Nd* r = 0; u16 i = k->i; if (i <= 127) r = &p->e[i]; if (r->g != k->g) __asm__ volatile ("tw 31,1,1"); if (!r->fl) { fn_00b2ac1c((char*)p + 8, r->id); r->fl = 1; } r->rs(); p->put(i); }''',
'''void f(Pl** h, Ky* k) { u16 i = k->i; Pl* p = *h; Nd* r = i <= 127 ? &p->e[i] : 0; if (r->g != k->g) __asm__ volatile ("tw 31,1,1"); if (!r->fl) { fn_00b2ac1c((char*)p + 8, r->id); r->fl = 1; } r->rs(); p->put(i); }''']
pf=PF.replace('T& operator[](int i) { return d[i]; } };','void cl() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); n = 0; } } T& operator[](int i) { return d[i]; } };',1)
for g in ():
  for c in C.values():
    for t in PT:
      for b in B: ad('00b27f08','._Z1fPP2PlP2Ky',H.replace('GG',g).replace('NDM',N['a'].replace('CLR',c)).replace('PLM',P.replace('PT',t))+b,p=pf)
# 00af887c
H='''struct Sr { int a, b, c; u32 m; int e, f; int g; };
struct Q2 { int e, f; }; struct Ds { int a, b, c; u32 m; Q2 q; int x, y; };
struct Dc { char x[68]; u32 n; Sr s[1]; };
struct T { char x[288]; Op h; Pn<Ds> a; u32 tot; };
'''
B=['''void f(T* t, Dc* d) { if (d->n == 0) return; t->h = Op((Rx*)d); t->a.rs(d->n); u32 mx = 0; int sm = 0; for (u32 i = 0; i < d->n; i++) { BODY if (mx < d->s[i].m) mx = d->s[i].m; sm += d->s[i].e; } t->tot += sm * mx; }''']
BD=['Ds& o = t->a[i]; const Sr& s = d->s[i]; o.a = s.a; o.b = s.b; o.c = s.c; o.m = s.m; o.q.e = s.e; o.q.f = s.f;',
'Ds& o = t->a[i]; const Sr& s = d->s[i]; o.c = s.c; o.b = s.b; o.a = s.a; o.m = s.m; o.q.f = s.f; o.q.e = s.e;',
'Ds* o = &t->a[i]; Sr* s = &d->s[i]; Q2* q = &o->q; o->c = s->c; q->f = s->f; o->b = s->b; q->e = s->e; o->a = s->a; o->m = s->m;']
for b in BD: ad('00af887c','._Z1fP1TP2Dc',H+B[0].replace('BODY',b).replace('d->s[i].m) mx = d->s[i].m; sm += d->s[i].e','%s) mx = %s; sm += %s'%(('s->m','s->m','s->e') if '->q' in b else ('s.m','s.m','s.e'))))
V=list(F['00af887c'])
for l,t in V:
    F['00af887c'].append((l+'b',t.replace('u32 mx = 0;','Ds* ba = t->a.p; u32 mx = 0;').replace('t->a[i]','ba[i]')))
    F['00af887c'].append((l+'c',t.replace('u32 mx = 0;','Ds* ba = t->a.p; const Sr* sa = d->s; u32 mx = 0;').replace('t->a[i]','ba[i]').replace('&d->s[i]','(Sr*)&sa[i]').replace('d->s[i]','sa[i]')))
    F['00af887c'].append((l+'d',t.replace('T& operator[](int i)','T& operator[](u32 i)')))
RSV.append('void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; if (m) { T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; p = q; } }')
RSV.append('void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; p = q; } }')
rsv('00af887c')
# 00b64108
H='''typedef float V4 __attribute__((vector_size(16))); typedef __vector float VV;
struct Mx { VV a, b, c, d; }; struct M3 { VV a, b, c; };
struct Bn { char x[48]; VV p, q, r; Mx m; };
struct Df { char x[24]; Bn** b; int n; Df* s; };
struct Sk { char x[16]; u8 fl; char y[11]; Df* d; };
struct Ob { int w[4]; u8 fl; char y[44]; Ob(Df*); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
extern "C" { Mx* fn_00b65d90(void*); M3* fn_00b65d98(void*); u32 fn_00b65d88(void*); }
'''
CP=['o.d = s.d; o.a = s.a; o.b = s.b; o.c = s.c;','VV d = s.d, a = s.a, b = s.b, c = s.c; o.d = d; o.a = a; o.b = b; o.c = c;','o.a = s.a; o.b = s.b; o.c = s.c; o.d = s.d;']
for c in CP:
  for lp in ('for (u32 i = 0; i < n; i++)','for (int i = 0; i < n; i++)'):
   for q in ('Mx* A = fn_00b65d90(o); M3* B = fn_00b65d98(o); u32 n = fn_00b65d88(o);',):
    ad('00b64108','._Z1fPvPP2Sk',H+'static inline void cp(Mx& o, const Mx& s) { %s }\nOb* f(void*, Sk** h) { Df* d = (*h)->d; Ob* o = new Ob(d); %s %s { Bn* b = d->b[i]; cp(A[i], b->m); M3& t = B[i]; t.a = b->p; t.c = b->q; t.b = b->r; } o->fl = (*h)->fl; return o; }'%(c,q,lp))
for l,t in list(F['00b64108']):
    F['00b64108'].append((l+'m',t.replace('Ob* f(void*, Sk** h) { Df* d = (*h)->d;','static inline Ob* mk(Df* d) {').replace('o->fl = (*h)->fl; return o; }','return o; }\nOb* f(void*, Sk** h) { Ob* o = mk((*h)->d); o->fl = (*h)->fl; return o; }')))
if __name__=='__main__': main()
