import m8; from m8 import *
F.clear()
L={'A':'const Sr* s = d->s; Pn<Ds>& a = t->a; for (u32 i = 0; i < d->n; i++, s++) { Ds& o = a[i]; %s }',
'B':'const Sr* s = d->s; Ds* z = t->a.dt(); for (u32 i = 0; i < d->n; i++, s++) { Ds& o = z[i]; %s }',
'C':'const Sr* s = gs(d); Ds* z = t->a.dt(); for (u32 i = 0; i < d->n; i++, s++) { Ds& o = z[i]; %s }',
'D':'const Sr* s = gs(d); Ds* z = t->a.dt(); for (u32 i = 0; i < d->n; i++, s++, z++) { Ds& o = *z; %s }',
'E':'Ds* z = t->a.dt(); const Sr* s = gs(d); for (u32 i = 0; i < d->n; i++) { Ds& o = z[i]; %s s++; }'}
C2={'0':'o.p = s->p; st(&o.q, &s->q); ','1':'sp(&o.p, &s->p); st(&o.q, &s->q); ','2':'Q2& q = o.q; o.p.c = s->p.c; q.f = s->q.f; o.p.b = s->p.b; q.e = s->q.e; o.p.a = s->p.a; o.p.m = s->p.m; ',
'3':'Q2& q = o.q; o.p.a = s->p.a; o.p.b = s->p.b; o.p.c = s->p.c; q.e = s->q.e; q.f = s->q.f; o.p.m = s->p.m; ','4':'o.p.c = s->p.c; o.p.b = s->p.b; o.p.a = s->p.a; o.p.m = s->p.m; st(&o.q, &s->q); '}
X='''static inline void st(Q2* a, const Q2* b) { a->f = b->f; a->e = b->e; }
static inline void sp(Pt* a, const Pt* b) { a->c = b->c; a->b = b->b; a->a = b->a; a->m = b->m; }
'''
R={'n':'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } }',
'c':'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } }'}
for l in L:
  for c in C2:
    for m in '01':
     for r in R:
      b=L[l]%(C2[c]+M[m])
      F.setdefault('00af887c',[]).append((l+c+m+r,W+PF.replace(RI,R[r]).replace('T& operator[](int i) { return p[i]; }','T* dt() { return p; } T& operator[](u32 i) { return p[i]; }')+H+X+'static inline const Sr* gs(const Dc* d) { return d->s; }\nvoid f(T* t, Dc* d) { if (d->n == 0) return; t->h = Op((Rx*)d); t->a.rs(d->n); u32 mx = 0; u32 sm = 0; %s t->tot += sm * mx; }\n// as ._Z1fP1TP2Dc 00af887c\n'%b))
if __name__=='__main__': main()
