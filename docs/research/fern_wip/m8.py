import m7; from m7 import *
F.clear()
L={'p':'const Sr* s = d->s; for (u32 i = 0; i < d->n; i++, s++) { Ds& o = t->a[i]; %s }',
'P':'const Sr* s = d->s; for (u32 i = 0; i < d->n; i++, s++) { Ds& o = t->a.p[i]; %s }',
'b':'const Sr* s = d->s; Ds* z = t->a.p; for (u32 i = 0; i < d->n; i++, s++) { Ds& o = z[i]; %s }',
'w':'const Sr* s = d->s; Ds* z = t->a.p; for (u32 i = 0; i < d->n; i++, s++, z++) { Ds& o = *z; %s }',
'g':'const Sr* s = gs(d); for (u32 i = 0; i < d->n; i++) { Ds& o = t->a[i]; const Sr& s_ = s[i]; %s }',
'i':'const Sr* s = d->s; for (int i = 0; i < d->n; i++, s++) { Ds& o = t->a[i]; %s }'}
C={'r':'o.p.c = s->p.c; o.p.b = s->p.b; o.p.a = s->p.a; o.q.f = s->q.f; o.q.e = s->q.e; o.p.m = s->p.m; ',
'P':'o.p = s->p; o.q = s->q; ',
'x':'o.p.c = s->p.c; o.q.f = s->q.f; o.p.b = s->p.b; o.q.e = s->q.e; o.p.a = s->p.a; o.p.m = s->p.m; ',
'e':'o.p.a = s->p.a; o.p.b = s->p.b; o.p.c = s->p.c; o.p.m = s->p.m; o.q.e = s->q.e; o.q.f = s->q.f; '}
M={'0':'if (mx < s->p.m) mx = s->p.m; sm += s->q.e;','1':'sm += o.q.e; if (mx < o.p.m) mx = o.p.m;','2':'mx = mx < s->p.m ? s->p.m : mx; sm += s->q.e;'}
for l in L:
  for c in C:
    for m in M:
      b=L[l]%(C[c]+M[m])
      if l=='g': b=b.replace('s->','s_.')
      ad('00af887c','._Z1fP1TP2Dc',H+'static inline const Sr* gs(const Dc* d) { return d->s; }\nvoid f(T* t, Dc* d) { if (d->n == 0) return; t->h = Op((Rx*)d); t->a.rs(d->n); u32 mx = 0; u32 sm = 0; %s t->tot += sm * mx; }'%b,p=PF.replace(RI,RSV[1]))
      F['00af887c'][-1]=(l+c+m,F['00af887c'][-1][1])
if __name__=='__main__': main()
