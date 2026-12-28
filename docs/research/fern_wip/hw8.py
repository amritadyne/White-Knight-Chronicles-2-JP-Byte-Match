from hw6 import *
D0='virtual void z0();'
X2='const Ph* me() const { return this; } void dc6(Sp* o) const; void dc7(Ph* const& o) const { o->m_136 = m_136; o->m_148 = m_148; } const Ar<RO*>& a1() const { return m_136; } const Ar<RO*>& a2() const { return m_148; } Ar<RO*>& a1() { return m_136; } Ar<RO*>& a2() { return m_148; } const Ar<Pt>& a3() const { return m_120; } Ar<Pt>& a3() { return m_120; } '
tt=rp(('const Cb* co()',X2+'const Cb* co()'),('Ph* Sp::cl()','inline void Ph::dc6(Sp* o) const { o->m_136 = m_136; o->m_148 = m_148; }\nPh* Sp::cl()'))(t).replace('struct Ph :','struct Sp; struct Ph :')
cps=cp+['dc6(p); p->m_120 = m_120;','dc7(p); p->m_120 = m_120;','p->a1() = a1(); p->a2() = a2(); p->a3() = a3();','p->m_136 = a1(); p->m_148 = a2(); p->m_120 = m_120;','p->m_136 = me()->m_136; p->m_148 = me()->m_148; p->m_120 = m_120;','{ const Ph* o = this; p->m_136 = o->m_136; p->m_148 = o->m_148; } p->m_120 = m_120;','p->m_136 = m_136; { const Ph* o = this; p->m_148 = o->m_148; } p->m_120 = m_120;','p->m_136 = m_136; p->m_148 = ((const Ph*)this)->m_148; p->m_120 = m_120;','p->m_136 = m_136; p->m_148 = a2(); p->m_120 = m_120;']
nws=[nw[3],nw[1],nw[5]]; nws+=[x.replace('Sp* p = new','Ph* p = new') for x in nws]+[x.replace('Sp* p = new Sp','Ph* p = mk').replace(';','; ') for x in nws[:0]]
V=[(str(i)+'_'+str(j),(B,x+' '+y+' return p;')) for i,x in enumerate(nws) for j,y in enumerate(cps)]
if __name__=='__main__':
  go('00e04148',tt,V,m=60)
