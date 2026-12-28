from co3 import *
RZ['k']='void resize(const u32& n, const E& c = E()) { if (n <= m_n) erase(n); else append(n - m_n, c, 0); }\n  Bs& append(u32 n, const E& c, int) { return appendi(n, c); }'
RZ['l']='void resize(u32 n) { if (m_n < n) appendi(n - m_n, E()); else if (n < m_n) erase(n); }'
RZ['m']='void resize(u32 n) { if (n <= size()) erase(n); else appendi(n - size(), E()); }'
RZ['n']='void resize(u32 n) { if (size() < n) appendi(n - size(), E()); else erase(n); }'
RZ['o']='void resize(u32 n, E c = E()) { if (!(m_n < n)) erase(n, (u32)-1); else appendi(n - m_n, c); }'
RZ['p']='void resize(u32 n) { const u32& z = n; if (z <= m_n) erase(n); else appendi(n - m_n, E()); }'
RZ['q']='void resize(u32 n) { const u32& z = m_n; if (n <= z) erase(n); else appendi(n - z, E()); }'
FR='Bs<E> fn_0104ebb4(const Co_0104ebb4* t, const E* f, const E* l) {\n  %s\n  return s;\n}\n// as ._Z11fn_0104ebb4PK11Co_0104ebb4PKcS3_ 0104ebb4\n'
FT={'0':FN%('u32','@@'),'i':FR%'Bs<E> s; u32 c;\n  @@\n  s.resize(c);','j':FR%'Bs<E> s; u32 c = l - f;\n  @@\n  s.resize(c);'}
if __name__=='__main__':
  J=[]
  b_=SIG['v'][0]+'\n  '+DC_[0]+'\n  if (l2[-1] != 0) { s.assign(f2, l2); f2 = s.cstr(); }\n  '+LL[0].replace('@',EX[0][0])+'\n}\n'
  for l,c,r,ft in itertools.product(LV,CM,RZ,('0','i')):
    J.append(((HP+b_+FT[ft].replace('@@',lv(l,c))).replace(RO,RZ[r]),l+c+r+ft))
  R=ev(J,out='co4',top=10)
  for (s,k),r in zip(J,R): pass
  def L(j): O=O_(j[0]); return (len(O) if O else 0,j[1])
  with ThreadPoolExecutor(4) as p: Q=list(p.map(L,J))
  print([q for q in Q if q[0]>320][:30])
