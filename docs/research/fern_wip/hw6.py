from hw5 import *
B='Sp* p = new Sp(m_16.m_0, m_160, m_16.m_28); p->m_136 = m_136; p->m_148 = m_148; p->m_120 = m_120; return p;'
D='virtual ~Ph() {} };'
nw=['const Sk* s = m_16.m_0; const u32 f = m_16.m_28; Sp* p = new Sp(s, m_160, f);','const Cb& c = m_16; const Sk* s = c.m_0; const u32 f = c.m_28; Sp* p = new Sp(s, m_160, f);','const Cb* c = &m_16; const Sk* s = c->m_0; const u32 f = c->m_28; Sp* p = new Sp(s, m_160, f);','const Cb* c = co(); const Sk* s = c->m_0; const u32 f = c->m_28; Sp* p = new Sp(s, tr(), f);','const Sk* s = co()->sh(); const u32 f = co()->fi(); Sp* p = new Sp(s, tr(), f);','const Cb* c = co(); Sp* p = new Sp(c->sh(), tr(), c->fi());','const Sk* s = co()->sh(); const u32 f = co()->fi(); const Tr& t = tr(); Sp* p = new Sp(s, t, f);']
cp=['p->m_136 = m_136; p->m_148 = m_148; p->m_120 = m_120;','p->m_136 = this->m_136; p->m_148 = this->m_148; p->m_120 = m_120;','p->dc(*this); p->m_120 = m_120;','p->dc(*this);','p->dc2(this);','dc3(p);','p->dc4(this); p->m_120 = m_120;','dc5(p); p->m_120 = m_120;','dc5(p); p->wo(*this);','dc5(p); p->wo2(this);','p->dc4(this); p->wo2(this);','dc5(p); wo3(p);']
X='''const Cb* co() const { return &m_16; } const Tr& tr() const { return m_160; }
 void dc(const Ph& o) { m_136 = o.m_136; m_148 = o.m_148; } void dc2(const Ph* o) { m_136 = o->m_136; m_148 = o->m_148; m_120 = o->m_120; } void dc4(const Ph* o) { m_136 = o->m_136; m_148 = o->m_148; }
 void dc3(Ph* o) const { o->m_136 = m_136; o->m_148 = m_148; o->m_120 = m_120; } void dc5(Ph* o) const { o->m_136 = m_136; o->m_148 = m_148; }
 void wo(const Ph& o) { m_120 = o.m_120; } void wo2(const Ph* o) { m_120 = o->m_120; } void wo3(Ph* o) const { o->m_120 = m_120; } '''
t=rp((D,X+D),('u32 m_28; };','u32 m_28; const Sk* sh() const { return m_0; } u32 fi() const { return m_28; } };'))(t)
V=[(str(i)+'_'+str(j)+a,(B,x+' '+y+' return p;'),*( [('m_120; } void dc4','m_120; } void dc4')] )) for i,x in enumerate(nw+[B.split(' p->m_136')[0]]) for j,y in enumerate(cp) for a in ('',)]
if __name__=='__main__': go('00e04148',t,V,m=70)
