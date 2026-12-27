from gg import *
x=g('00dd0e58')
x=x.replace("struct Sw {","static inline void* c2(const Cd* a, const Cd* b, const In* i, Mg* m) { @{b2} } struct Sw {")
x=opt(x,'cr',['r->m_12 = c2(&n, &b, &i, m);'])
x=x[:-1]+",b2=['const int x = a->m_0->m_12; const int y = b->m_0->m_12; const Di* d = i->m_0; int t; if (i->m_80) t = d->m_1440[x][y]; else t = d->m_416[x][y]; return d->m_2464[t].f[0](*a, *b, *i, m);','const Di* d = i->m_0; const int x = a->m_0->m_12; const int y = b->m_0->m_12; int t; if (i->m_80) t = d->m_1440[x][y]; else t = d->m_416[x][y]; return d->m_2464[t].f[0](*a, *b, *i, m);','const Di* d = i->m_0; int t; if (i->m_80) t = d->m_1440[a->m_0->m_12][b->m_0->m_12]; else t = d->m_416[a->m_0->m_12][b->m_0->m_12]; return d->m_2464[t].f[0](*a, *b, *i, m);','const int x = a->m_0->m_12; const int y = b->m_0->m_12; const Di* d = i->m_0; const u8 t = i->m_80 ? d->m_1440[x][y] : d->m_416[x][y]; return d->m_2464[t].f[0](*a, *b, *i, m);'])"
print(x)
x=g('00d80ef0').replace('struct Sc { u32 z[4]; Ct m_16; const Ct* gc() const { return &m_16; }','struct S0 { virtual void s0(); u32 z[3]; }; struct Sc : S0, Ct {').replace('c.fk()','fk()').replace('c.nk(','nk(').replace('c.cs(','cs(')
x=opt(x,'b',['const Sh* s = cs(k, bf); Ab a; s->ga(t, f, a);','Ab a; const Sh* s = cs(k, bf); s->ga(t, f, a);'])
x=opt(x,'gc',['']); print(x)
x=g('00d7ed88').replace('t.col(0)','t.@{k0}').replace('t.col(3)','t.@{k3}').replace("ri(const Tf& t, V4 v) { V4 a = t.@{k0}.q, b = t.col(1).q, c = t.col(2).q;","ri(const Tf& t, V4 v) { @{lo}")
x=opt(x,'m0',['(*(const hkV*)m_4)'])
print(x[:-1]+",k0=['c0'],k3=['c3','col(3)'],lo=['V4 a = t.c0.q, b = t.col(1).q, c = t.col(2).q;','V4 a = t.c0.q, c = t.col(2).q, b = t.col(1).q;','V4 a = t.c0.q; V4 c = t.c2.q; V4 b = t.c1.q;'])")
