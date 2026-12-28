from co17 import *
A1='Bs& appendi(u32 n, E c) {'
i=HP.index(A1); j=HP.index('return *this;\n  }',i)+len('return *this;\n  }'); AB=HP[i:j]
RO_x='void resize(u32 n) { if (n <= m_n) erase(n); else appendi(n - m_n, E()); }'
def exv(s,ab,rs='if (n <= m_n) erase(n); else appendx9(n - m_n, E());'):
  s=s.replace(AB,AB+'\n  '+ab.replace('appendi','appendx9')+'\n  void rz9(u32 n) { %s }'%rs)
  k=s.rindex('s.resize(c);'); return s[:k]+s[k:].replace('s.resize(c);','s.rz9(c);')
V={'same':AB,'exp1':AB.replace('if (0 < n && grow(k = m_n + n))','if (__builtin_expect(0 < n, 1) && grow(k = m_n + n))'),'exp0':AB.replace('if (0 < n && grow(k = m_n + n))','if (__builtin_expect(0 < n, 0) && grow(k = m_n + n))'),
'expg':AB.replace('if (0 < n && grow(k = m_n + n))','if (0 < n && __builtin_expect(grow(k = m_n + n), 1))'),'expx':AB.replace('if ((u32)-1 - m_n <= n)','if (__builtin_expect((u32)-1 - m_n <= n, 0))'),'expx1':AB.replace('if ((u32)-1 - m_n <= n)','if (__builtin_expect((u32)-1 - m_n <= n, 1))')}
if __name__=='__main__':
  J=[]
  for i,e in itertools.product('s0r','01'):
    b0=m16('k9','0',i,'a','t','0',0,int(e),0)
    for v in V:
      for w,rs in (('',None),('e1','if (__builtin_expect(n <= m_n, 1)) erase(n); else appendx9(n - m_n, E());'),('e0','if (__builtin_expect(n <= m_n, 0)) erase(n); else appendx9(n - m_n, E());')):
        J.append((exv(b0,V[v],rs) if rs else exv(b0,V[v]),i+e+v+w))
  s=evm(J,top=16,out='co18'); msd(s); show(s,w=300)
