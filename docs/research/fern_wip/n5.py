import n3; from n3 import *
F.clear()
BD={'a':'X.c = S.c; X.q.f = S.f; X.b = S.b; X.q.e = S.e; X.a = S.a; X.m = S.m; ','b':'X.a = S.a; X.b = S.b; X.c = S.c; X.m = S.m; X.q.e = S.e; X.q.f = S.f; ','c':'X.c = S.c; X.b = S.b; X.a = S.a; X.q.f = S.f; X.q.e = S.e; X.m = S.m; ','d':'X.q.f = S.f; X.q.e = S.e; X.c = S.c; X.b = S.b; X.a = S.a; X.m = S.m; '}
MM={'0':'if (mx < S.m) mx = S.m; sm += S.e;','1':'if (mx < X.m) mx = X.m; sm += X.q.e;','2':'sm += S.e; if (mx < S.m) mx = S.m;','3':'mx = mxx(mx, S.m); sm += S.e;'}
for h in 'ps':
 for it in ('int','u32'):
  for ix in ('int','u32'):
   for b in BD:
    for m in MM:
     for (px,ps) in (('t->a[i]','d->s[i]'),('o','d->s[i]'),('t->a[i]','s')):
      body=(BD[b]+MM[m]).replace('X.',px+'.').replace('S.',ps+'.')
      if h=='p': 
          for c in 'abcm': body=body.replace(px+'.%s '%c,px+'.p.%s '%c).replace(px+'.%s;'%c,px+'.p.%s;'%c).replace(px+'.%s)'%c,px+'.p.%s)'%c)
      pre=('Ds& o = t->a[i]; ' if px=='o' else '')+('const Sr& s = d->s[i]; ' if ps=='s' else '')
      F.setdefault('00af887c',[]).append((h+it[0]+ix[0]+b+m+str(len(px))+str(len(ps)),W+PLN+PF.replace(RI,R['n']).replace('T& operator[](int i) { return p[i]; }','T& operator[](%s i) { return p[i]; }'%ix)+HS[h]+'static inline u32 mxx(u32 a, u32 b) { return a < b ? b : a; }\nvoid f(T* t, Dc* d) { if (d->n == 0) return; t->h = Op((Rx*)d); t->a.rs(d->n); u32 mx = 0; u32 sm = 0; for (%s i = 0; i < d->n; i++) { %s } t->tot += sm * mx; }\n// as ._Z1fP1TP2Dc 00af887c\n'%(it,pre+body)))
if __name__=='__main__': main()
