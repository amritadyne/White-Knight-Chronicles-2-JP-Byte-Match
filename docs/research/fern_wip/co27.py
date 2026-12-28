from co25 import *
RZ['I']='void resize(int n) { if ((u32)n <= m_n) erase(n); else appendi(n - m_n, E()); }'
RZ['J']='void resize(int n) { if (m_n >= (u32)n) erase(n); else appendi(n - m_n, E()); }'
RZ['K']='void resize(int n) { if (m_n < (u32)n) appendi(n - m_n, E()); else erase(n); }'
RZ['L']='void resize(int n, E c = E()) { if ((u32)n <= m_n) erase(n); else appendi(n - m_n, c); }'
RZ['M']='void resize(const int& n) { if ((u32)n <= m_n) erase(n); else appendi(n - m_n, E()); }'
if __name__=='__main__':
  J=[(m24(a,q,i,e,t,lo,r=r),a+q+i+str(e)+t+lo+r) for a in '125' for q in 'ab' for i in '0' for e in (0,1) for t in ('uiii','iiii','uiui','iuii') for lo in 'ga' for r in 'IJKM']
  print(len(J)); runj2(J,top=30)
