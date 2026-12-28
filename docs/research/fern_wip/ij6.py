from ij1 import *
b=open(S+'/hp/ij5.cpp').read(); init('00dc2200',b)
call='CA* const c = in.na(nb, b, g);'; K='Kp& k = m_c.xu(); '+call+' k.k = i; k.a = c;'; assert K in b
KS=[K,'Kp& k = m_c.xu(); k.a = in.na(nb, b, g); k.k = i;','Kp& k = m_c.xu(); k.k = i; k.a = in.na(nb, b, g);','Kp* const k = &m_c.xu(); CA* const c = in.na(nb, b, g); k->k = i; k->a = c;']
SIG='const In& in, Mg* g'
J=[]
for kk in KS:
  y=b.replace(K,kk)
  for n,pre,cl in (('0','','in.na(nb, b, g)'),('fnl','','in.m_d->fn(nb.m_s->m_c, b.m_s->m_c, in.m_pr != 0)(nb, b, in, g)'),('fv','','({ Fn f = in.m_d->fn(nb.m_s->m_c, b.m_s->m_c, in.m_pr != 0); f(nb, b, in, g); })'),('mgp','Mg* const mg = g; ','in.na(nb, b, mg)'),('inp','const In* const ip = &in; ','ip->na(nb, b, g)'),('inpm','Mg* const mg = g; const In* const ip = &in; ','ip->na(nb, b, mg)'),('minp','const In* const ip = &in; Mg* const mg = g; ','ip->na(nb, b, mg)'),('st','','in.nas(in, nb, b, g)'),('st2','','In::nat(nb, b, in, g)'),('bp','const Cd* const bp = &b; ','in.na(nb, *bp, g)')):
    z=y.replace('in.na(nb, b, g)',cl)
    z=z.replace('  Sp sp(','  '+pre+'Sp sp(')
    z=z.replace('CA* na(const Cd& a','static CA* nas(const In& t, const Cd& a, const Cd& b, Mg* m) { return t.m_d->fn(a.m_s->m_c, b.m_s->m_c, t.m_pr != 0)(a, b, t, m); } static CA* nat(const Cd& a, const Cd& b, const In& t, Mg* m) { return t.m_d->fn(a.m_s->m_c, b.m_s->m_c, t.m_pr != 0)(a, b, t, m); } CA* na(const Cd& a',1)
    J.append((z,(KS.index(kk),n)))
for n,o,x in (('ty1','Mg* m) const { return m_d->fn(','Mg* m) const { const Di* const d = m_d; const int tp = a.m_s->m_c; return d->fn('),('mg','m_g(g) {}','m_g(g) { }'),('Fnp','typedef CA* (*Fn)(const Cd&, const Cd&, const In&, Mg*);','typedef CA* (*Fn)(const Cd&, const Cd&, const In&, void*);'),('Fnr','typedef CA* (*Fn)(const Cd&, const Cd&, const In&, Mg*);','typedef CA& (*Fn)(const Cd&, const Cd&, const In&, Mg*);'),('sw','CA(Mg* g)','CA(Mg* const g)')): J.append((b.replace(o,x),n))
ev(J,out='hp/ij6',top=6)
sys_=0
