import m6; from m6 import *
o={k:list(v) for k,v in F.items()}; F.clear()
H='''struct Q2 { int e, f; }; struct Pt { int a, b, c; u32 m; };
struct Sr { Pt p; Q2 q; int g; };
struct Ds { Pt p; Q2 q; int x, y; };
struct Dc { char x[68]; u32 n; Sr s[1]; };
struct T { char x[288]; Op h; Pn<Ds> a; u32 tot; };
'''
CPS={'e':'o.p.a = s.p.a; o.p.b = s.p.b; o.p.c = s.p.c; o.p.m = s.p.m; o.q.e = s.q.e; o.q.f = s.q.f;',
'r':'o.p.c = s.p.c; o.p.b = s.p.b; o.p.a = s.p.a; o.q.f = s.q.f; o.q.e = s.q.e; o.p.m = s.p.m;',
'q':'Q2& q = o.q; o.p.c = s.p.c; o.p.b = s.p.b; q.f = s.q.f; q.e = s.q.e; o.p.a = s.p.a; o.p.m = s.p.m;'}
for ck,c in CPS.items():
  for it in ('int','u32'):
    for mk_ in ('if (mx < s.p.m) mx = s.p.m; sm += s.q.e;','sm += s.q.e; if (mx < s.p.m) mx = s.p.m;','if (o.p.m > mx) mx = o.p.m; sm += o.q.e;','mx = mx < o.p.m ? o.p.m : mx; sm += o.q.e;'):
      for rs in (RSV[1],RSV[0]):
        ad('00af887c','._Z1fP1TP2Dc',(H+'void f(T* t, Dc* d) { if (d->n == 0) return; t->h = Op((Rx*)d); t->a.rs(d->n); u32 mx = 0; u32 sm = 0; for (%s i = 0; i < d->n; i++) { Ds& o = t->a[i]; const Sr& s = d->s[i]; %s %s } t->tot += sm * mx; }'%(it,c,mk_)),p=PF.replace(RI,rs))
for l,t in o['00b64108'][:6:2]:
    for it in ('int','u32'):
      for body in ('Bn* b = d->b[i]; cp(A[i], b->m); M3& t = B[i]; t.a = b->p; t.c = b->q; t.b = b->r;','cp(A[i], d->b[i]->m); M3& t = B[i]; const Bn* b = d->b[i]; t.a = b->p; t.c = b->q; t.b = b->r;','const Bn& b = *d->b[i]; Mx& a = A[i]; M3& t = B[i]; cp(a, b.m); t.a = b.p; t.c = b.q; t.b = b.r;'):
        a=re.sub(r'static inline void cp.*',lambda m:m.group(0),t)
        a=re.sub(r'for \((u32|int) i','for (%s i'%it,a); a=re.sub(r'\{ Bn\* b = d->b\[i\].*?b->r; \}',lambda m:'{ '+body+' }',a)
        F.setdefault('00b64108',[]).append((l+it[0]+str(len(F.get('00b64108',[]))),a))
        F['00b64108'].append((F['00b64108'][-1][0]+'m',a.replace('Ob* f(void*, Sk** h) { Df* d = (*h)->d; Ob* o = new Ob(d);','static inline void ini(Ob* o, Df* d) {').replace('o->fl = (*h)->fl; return o; }','}\nOb* f(void*, Sk** h) { Df* d = (*h)->d; Ob* o = new Ob(d); ini(o, d); o->fl = (*h)->fl; return o; }')))
if __name__=='__main__': main()
