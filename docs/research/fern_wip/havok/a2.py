import subprocess
s0=open('build/try/pq.cpp').read()
A='d->f[d->tb[sa->ty * 32 + sb->ty]].lc(*c.a, *c.b, t, f, (&c)->r2 != 0 ? &g : 0);'; D='const Dp* const d = ci->d.p;'
T='typedef void (*Lf)(const Bo&, const Bo&, const Ic&, Fb&, Fb*); '
V={'fnptr':(D,'__typeof__(&*d->f[0].lc) lf = d->f[d->tb[sa->ty * 32 + sb->ty]].lc; lf(*c.a, *c.b, t, f, c.r2 ? &g : 0);'),
'idx':(D,'const int ix = d->tb[sa->ty * 32 + sb->ty]; d->f[ix].lc(*c.a, *c.b, t, f, c.r2 ? &g : 0);'),
'ref':(D,'const F2& fe = d->f[d->tb[sa->ty * 32 + sb->ty]]; fe.lc(*c.a, *c.b, t, f, c.r2 ? &g : 0);'),
'tys':(D,'const int ta = sa->ty, tb = sb->ty; d->f[d->tb[ta * 32 + tb]].lc(*c.a, *c.b, t, f, c.r2 ? &g : 0);'),
'tysf':(D,'const int ta = sa->ty, tb = sb->ty; __typeof__(&*d->f[0].lc) lf = d->f[d->tb[ta * 32 + tb]].lc; lf(*c.a, *c.b, t, f, c.r2 ? &g : 0);')}
for k,(d,c) in V.items():
  s=s0.replace(D,d).replace(A,c)
  for w in (0,1):
    if w: s=s.replace('t.tol = j->tol; const Sh* const sa = c.a->s; const Sh* const sb = c.b->s;','const Sh* const sa = c.a->s; const Sh* const sb = c.b->s; t.tol = j->tol;')
    open('build/try/pr.cpp','w').write(s)
    r=[subprocess.run('python3 tools/try.py build/try/pr.cpp -O3 -fno-strict-aliasing -fno-exceptions %s | tail -1'%x,shell=True,capture_output=True,text=True).stdout.strip()[-60:] for x in ('','-fno-tree-dominator-opts')]
    print(k,w,r)
