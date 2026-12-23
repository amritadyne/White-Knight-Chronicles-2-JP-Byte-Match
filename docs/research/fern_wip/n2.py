import n1; from n1 import *
F.clear()
L={'A':'const Sr* s = d->s; Pn<Ds>& a = t->a; for (u32 i = 0; i < d->n; i++, s++) { Ds& o = a[i]; %s }',
'F':'Pn<Ds>& a = t->a; for (u32 i = 0; i < d->n; i++) { const Sr* s = &d->s[i]; Ds& o = a[i]; %s }',
'G':'Pn<Ds>& a = t->a; for (u32 i = 0; i < d->n; i++) { Ds& o = a[i]; const Sr* s = &d->s[i]; %s }',
'H':'const Sr* s = gs(d); Pn<Ds>& a = t->a; for (u32 i = 0; i < d->n; i++) { Ds& o = a[i]; %s s++; }'}
C2={'2':'Q2& q = o.q; o.p.c = s->p.c; q.f = s->q.f; o.p.b = s->p.b; q.e = s->q.e; o.p.a = s->p.a; ',
'a':'Q2* q = &o.q; int c = s->p.c, f = s->q.f; o.p.c = c; int b = s->p.b; q->f = f; o.p.b = b; int e = s->q.e; q->e = e; o.p.a = s->p.a; ',
'b':'Q2* q = &o.q; o.p.c = s->p.c; o.p.b = s->p.b; o.p.a = s->p.a; q->f = s->q.f; q->e = s->q.e; ',
'd':'o.p.c = s->p.c; o.p.b = s->p.b; o.p.a = s->p.a; new (&o.q) Q2(s->q); '}
M={'0':'o.p.m = s->p.m; if (mx < s->p.m) mx = s->p.m; sm += s->q.e;','1':'u32 m = s->p.m; o.p.m = m; if (mx < m) mx = m; sm += q->e;','2':'o.p.m = s->p.m; if (mx < o.p.m) mx = o.p.m; sm += q->e;','3':'u32 m = s->p.m; o.p.m = m; int e_ = s->q.e; if (mx < m) mx = m; sm += e_;'}
for l in L:
  for c in C2:
    for m in M:
     for r in 'cn':
      b=L[l]%(C2[c]+(M[m].replace('q->','q.') if c=='2' else M[m].replace('q->','o.q.') if c=='d' else M[m]))
      F.setdefault('00af887c',[]).append((l+c+m+r,W+PLN+PF.replace(RI,R[r]).replace('T& operator[](int i) { return p[i]; }','T* dt() { return p; } T& operator[](u32 i) { return p[i]; }')+H+X+'static inline const Sr* gs(const Dc* d) { return d->s; }\nvoid f(T* t, Dc* d) { if (d->n == 0) return; t->h = Op((Rx*)d); t->a.rs(d->n); u32 mx = 0; u32 sm = 0; %s t->tot += sm * mx; }\n// as ._Z1fP1TP2Dc 00af887c\n'%b))
if __name__=='__main__': main()
