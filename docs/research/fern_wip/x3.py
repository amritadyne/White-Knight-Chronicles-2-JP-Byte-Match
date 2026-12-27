from alt2 import R
R('00dd0ba0',[('d->ge(c.m_0->m_12, b.m_0->m_12).f[3](c, b, i, m, o);',['const Fe& e = d->ge(c.m_0->m_12, b.m_0->m_12); e.f3(c, b, i, m, o);']),('struct Fe { Fp f[5]; };',['struct Fe { Fp f[3]; Fp f3; u8 h, j; };'])])
for a,k in (('00dd1c38',2),('00dd1d48',1)):
    n=' '.join('Fp f%d;'%i for i in range(5))
    R(a,[('struct Fe { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } };',['struct Fe { %s };'%n]),('i.m_0->ge(d.m_0->m_12, a.m_0->m_12)[%d](d, a, i, &l);'%k,['i.m_0->ge(d.m_0->m_12, a.m_0->m_12).f%d(d, a, i, &l);'%k,'const Fe& e = i.m_0->ge(d.m_0->m_12, a.m_0->m_12); e.f%d(d, a, i, &l);'%k,'const Di* q = i.m_0; const Fe& e = q->ge(d.m_0->m_12, a.m_0->m_12); e.f%d(d, a, i, &l);'%k])])
