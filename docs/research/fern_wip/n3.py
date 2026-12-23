import n2; from n2 import *
F.clear()
HS={'s':H.replace('struct Sr { Pt p; Q2 q; int g; };','struct Sr { int a, b, c; u32 m; int e, f, g; };').replace('struct Ds { Pt p; Q2 q;','struct Ds { int a, b, c; u32 m; Q2 q;'),
'p':H.replace('struct Sr { Pt p; Q2 q; int g; };','struct Sr { int a, b, c; u32 m; int e, f, g; };')}
C2={'2':'Q2& q = o.q; o.p.c = s->c; q.f = s->f; o.p.b = s->b; q.e = s->e; o.p.a = s->a; ',
'4':'Q2& q = o.q; o.p.c = s->c; o.p.b = s->b; q.f = s->f; o.p.a = s->a; q.e = s->e; ',
'5':'Q2* q_ = &o.q; Q2& q = *q_; q.f = s->f; q.e = s->e; o.p.c = s->c; o.p.b = s->b; o.p.a = s->a; ',
'6':'Q2& q = o.q; o.p.a = s->a; o.p.b = s->b; o.p.c = s->c; q.e = s->e; q.f = s->f; ',
'b':'Q2& q = o.q; o.p.c = s->c; o.p.b = s->b; o.p.a = s->a; q.f = s->f; q.e = s->e; '}
M={'0':'o.p.m = s->m; if (mx < s->m) mx = s->m; sm += s->e;','1':'u32 m = s->m; o.p.m = m; if (mx < m) mx = m; sm += q.e;','2':'o.p.m = s->m; if (mx < o.p.m) mx = o.p.m; sm += q.e;','3':'o.p.m = s->m; sm += s->e; if (mx < s->m) mx = s->m;'}
for h in HS:
 for l in 'AFG':
  for c in C2:
    for m in M:
      b=L[l]%(C2[c]+M[m])
      if h=='s': b=b.replace('o.p.','o.')
      F.setdefault('00af887c',[]).append((h+l+c+m,W+PLN+PF.replace(RI,R['n']).replace('T& operator[](int i) { return p[i]; }','T* dt() { return p; } T& operator[](u32 i) { return p[i]; }')+HS[h]+'void f(T* t, Dc* d) { if (d->n == 0) return; t->h = Op((Rx*)d); t->a.rs(d->n); u32 mx = 0; u32 sm = 0; %s t->tot += sm * mx; }\n// as ._Z1fP1TP2Dc 00af887c\n'%b))
if __name__=='__main__': main()
