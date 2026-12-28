from ij1 import *
b=open(S+'/hp/ij5.cpp').read(); init('00dc2200',b)
J=[(b,'0')]
c0='CA* const c = in.na(nb, b, g);'
for sg in ('const Cd& a, const Cd& b, const In& in, Mg* const g','const Cd& a, const Cd& b, const In& in, Mg* g'):
 for x,n in ((c0,'c'),('Mg* const& gg = g; CA* const c = in.na(nb, b, gg);','gg'),('CA* const c = in.na(nb, b, (Mg*)(void*)g);','cast'),('CA* const c = in.na(nb, b, (Mg*)(unsigned long)g);','ul'),('CA* const c = ((const In&)*(const In*)(unsigned long)&in).na(nb, b, g);','inul'),('CA* const c = in.na(nb, b, m_g_());','mg')):
  for rv in ('m_c.rv(n);','if (m_c.cap() < n) m_c.rv(n);'):
   y=b.replace(c0,x).replace('m_c.rv(n);',rv).replace('virtual void c0(); };\nextern','virtual void c0(); Mg* m_g_() const { return m_g; } };\nextern'); J.append((y,(n,rv[:3],sg[-8:])))
   J.append((y.replace('CA(Mg* g) : m_g(g) {}','CA(Mg* g); ').replace('struct Kp {','inline CA::CA(Mg* g) : m_g(g) {}\nstruct Kp {'),(n,rv[:3],'oo')))
   J.append((y.replace('CA(Mg* g) : m_g(g) {}','CA(Mg* g) { set(g); } void set(Mg* g) { m_g = g; }'),(n,rv[:3],'set')))
for f in ('m_d->fn(a.m_s->m_c, b.m_s->m_c, m_pr != 0)(a, b, *this, m)',):
  for q in ('getD()->fn(a.m_s->m_c, b.m_s->m_c, m_pr != 0)(a, b, *this, m)','m_d->fn(a.m_s->m_c, b.m_s->m_c, pr())(a, b, *this, m)','getD()->fn(a.m_s->m_c, b.m_s->m_c, pr())(a, b, self(), m)','m_d->gf(a, b, *this)(a, b, *this, m)'):
    J.append((b.replace(f,q).replace('int m_pr; CA* na','int m_pr; const Di* getD() const { return m_d; } hkBool pr() const { return m_pr != 0; } const In& self() const { return *this; } CA* na'),q[:30]))
ev(J,out='hp/ij7',top=6)
