from hv1 import *; import itertools
s=open(S+'/hp/kl1b.cpp').read(); init('00f819d0',s); o='Tr& e = m_36[m_16 * i + off];'; assert o in s
I=['m_16 * i + off','i * m_16 + off','off + m_16 * i','off + i * m_16']
X=['Tr& e = m_36[%s];','const int k = %s; Tr& e = m_36[k];','Tr* const p_ = m_36 + (%s); Tr& e = *p_;','Tr* const b_ = m_36; Tr& e = b_[%s];','Tr* const b_ = m_36; const int k = %s; Tr& e = b_[k];','Tr& e = at(%s);','Tr& e = ax(i, off);','Tr* const b_ = &m_36[off]; Tr& e = b_[m_16 * i];','Tr* const r_ = row(i); Tr& e = r_[off];','Tr& e = (m_36 + off)[i * m_16];','Tr& e = ar[%s];','Tr* p_ = m_36; p_ += %s; Tr& e = *p_;','Tr& e = (&m_36[m_16 * i])[off];']
J=[]
for (a,x),(b,y) in itertools.product(enumerate(X),enumerate(I)):
  t=s.replace(o,(x%y if '%s' in x else x)).replace('void f(int off, const Tr& x); };','void f(int off, const Tr& x); Tr& at(int k) { return m_36[k]; } Tr& ax(int i, int k) { return m_36[i * m_16 + k]; } Tr* row(int i) { return &m_36[m_16 * i]; } };')
  if a==10: t=t.replace('Tr* m_36; int m_40;','Ar_ ar;').replace('m_40 / m_16','ar.n / m_16').replace('struct Vb {','struct Ar_ { Tr* d; int n, c; Tr& operator[](int i) { return d[i]; } }; struct Vb {').replace('m_36','ar.d')
  for l in range(2): J.append((t if l==0 else t.replace('i < m_40 / m_16; i++','i < m_40 / m_16; ++i').replace('for (int i','int n_ = m_16; for (int i').replace('int n_ = m_16; ',''),(a,b,l)))
ev(J,out='hp/kl2',top=8); raw(open(S+'/hp/kl2.cpp').read(),n=0,m=30)
