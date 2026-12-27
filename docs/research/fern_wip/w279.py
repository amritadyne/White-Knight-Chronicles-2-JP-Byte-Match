from gg import *
TF='hkV c0, c1, c2, c3; Tf() {} hkV& col(int i) { return (&c0)[i]; } const hkV& col(int i) const { return (&c0)[i]; } Tf(const Tf& o) { hkV* d = &c0; const hkV* s = &o.c0; hkV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; }'
x=g('00dd0e58'); i=x.index("CB.replace("); j=x.index("+'struct Sw")
x=x[:i]+"CB.replace('hkV c[4]; @{tc}',%r)"%TF+x[j:]; x=opt(x,'tc',['Tf() {}']); print(x)
for a in ('00db6ddc','00dba9b0'):
    x=g(a); i=x.index("+TP"); x=x[:i]+"+TP.replace(TP[TP.index('struct Tf {')+11:TP.index('}; static')],%r)"%(' '+TF+' ')+x[i+3:]; print(x)
x=g('00d80ef0').replace('struct Sc { u32 z[4]; Ct m_16;','struct S0 { virtual void s0(); u32 z[3]; }; struct Sc : S0, Ct {').replace('const Ct& c = m_16;','const Ct& c = *this;'); x=opt(x,'se',['o.se();','const V4 mn = spl(3.40282e+38f), mx = spl(-3.40282e+38f); o.m_0.q = mn; o.m_16.q = mx;']); print(x)
x=g('00d7ed88')
i=x.index('Rs* r = (Rs*)'); j=x.index("}',",i)
x=x[:i]+'const Cl* c = (const Cl*)((const char*)h + h->m_5); @{r} const Sh* s = c->m_0; if (s) { @{e} { const Tf& t = *c->m_8; @{q} m_32.m_32 = m_4[i].m_36; s->cr(m_32, *c, *r); } } return r->m_4; '+x[j:]
x=x[:-1]+",r=['Rs* r = (Rs*)(m_12 + i * m_16);','Rs* r = (Rs*)&m_12[m_16 * i];'],e=['if (m_8->en(m_4[i], *c))','const Ri& in = m_4[i]; if (m_8->en(in, *c))'],q=['m_32.m_0.q = ri(t, vec_sub(m_4->m_0.q, t.c[3].q)); m_32.m_16.q = ri(t, vec_sub(m_4[i].m_16.q, t.c[3].q));','rio(m_32.m_0, t, m_4->m_0); rio(m_32.m_16, t, m_4[i].m_16);'])"
x=x.replace('struct Hd {','static inline void rio(hkV& o, const Tf& t, const hkV& p) { o.q = ri(t, vec_sub(p.q, t.c[3].q)); } struct Hd {').replace('m_4[i].m_36','@{mi}').replace(",z=['']",",mi=['m_4[i].m_36']")
print(x)
