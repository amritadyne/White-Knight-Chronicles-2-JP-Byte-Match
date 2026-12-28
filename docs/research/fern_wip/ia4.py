from ia1 import *
b=open(S+'/hp/ia1.cpp').read(); init('00d74f50',b)
i=b.index('{ m_44 = 0;'); body=b[i:b.index('\n// as')]
J=[(b,'0')]
def ref(x,m,r): return x.replace(m,r)
x=ref(ref(body,'m_20.','qa.'),'m_32.','qb.')
x=x.replace('s.qa.','s.m_20.')
for n,d in (('r','Ar<u16>& qa = m_20; Ar<u32>& qb = m_32; '),('p','Ar<u16>* const pa = &m_20; Ar<u32>* const pb_ = &m_32; ')):
  y=x if n=='r' else x.replace('qa.','pa->').replace('qb.','pb_->')
  J.append((b.replace(body,y.replace('int a = 0',d+'int a = 0')),n)); J.append((b.replace(body,y.replace('m_8.ss(n);','m_8.ss(n);').replace('{ m_44',' { '+d+'m_44',1)),n+'1'))
# loop in a separate inline function
k=body.index('m_8.ss(n);')+10; lp=body[k:-2]
D='Mt(const Pt* p, int n);'; assert D in b
J.append((b.replace(body,body[:k]+' cpl(p, n); }').replace(D,'void cpl(const Pt* p, int n) { %s } '%lp+D),'fn'))
J.append((b.replace(body,body[:body.index('m_20.rv(a);')]+'cpl(p, n, a, b); }').replace(D,'void cpl(const Pt* p, int n, int a, int b) { %s } '%(body[body.index('m_20.rv(a);'):-2])+D),'fn2'))
# base class owns the arrays
for r in ('rs','rm'):
  pass
J.append((b.replace('rs(k < c2 ? c2 : k, sizeof(T));','AB* const a = this; a->rs(k < c2 ? c2 : k, sizeof(T));'),'ab'))
J.append((b.replace('const int o = cap(); if (o < k) { int c2','AB* const a = this; const int o = cap(); if (o < k) { int c2').replace(' rs(k < c2',' a->rs(k < c2'),'ab2'))
fr=b.replace('struct AB {','struct AB; void rsf(AB* a, int n, int s) __asm__("fn_00c86700"); void rsv(void* a, int n, int s) __asm__("fn_00c86700"); void rsr(AB& a, int n, int s) __asm__("fn_00c86700"); void rsl(unsigned long a, int n, int s) __asm__("fn_00c86700"); struct AB {')
J.append((fr.replace(' rs(k < c2',' rsf(this, k < c2'),'f')); J.append((fr.replace(' rs(k < c2',' rsv(this, k < c2'),'v')); J.append((fr.replace(' rs(k < c2',' rsr(*this, k < c2'),'rr')); 
J.append((fr.replace('const int o = cap(); if (o < k) { int c2','const unsigned long a = (unsigned long)this; const int o = cap(); if (o < k) { int c2').replace(' rs(k < c2',' rsl(a, k < c2'),'l'))
ev(J,out='hp/ia4',top=12); s=open(S+'/hp/ia4.cpp').read(); show(s)
