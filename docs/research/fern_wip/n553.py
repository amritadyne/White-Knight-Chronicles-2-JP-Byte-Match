import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n551 import *
E0='''    if (m_n < off) ((Xb*)this)->xran();
    u32 k = m_n - off;
    if (k < n) n = k;'''
assert E0 in H
ER=[E0,E0.replace('if (k < n) n = k;','n = k < n ? k : n;'),E0.replace('u32 k = m_n - off;\n    if (k < n) n = k;','if (m_n - off < n) n = m_n - off;')]
RZ=[RR for RR in ['void resize(u32 n) { if (n <= m_n) erase(n); else appendi(n - m_n, E()); }','void resize(u32 n) { resize(n, E()); }\n  void resize(u32 n, E c) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }','void resize(u32 n) { resize(n, E()); }\n  void resize(u32 n, const E& c) { if (n <= m_n) erase(n); else appendi(n - m_n, c); }','void resize(u32 n) { if (n <= m_n) erase(n, (u32)-1); else append2(n - m_n); }\n  void append2(u32 n) { appendi(n, E()); }']]
XT=['','x','s','xs']
J=[]
for (fi,f),(ei,e),(qi,q),(zi,z),x,(di,d) in itertools.product([(i,F3[i]) for i in (0,)]+[(20,F[0]),(21,F[3])],[(i,EE[i]) for i in (0,3)],enumerate(ER),enumerate(RZ),XT,enumerate(D[:2])):
  s=P0%(d,LL[0].replace('@1',e[0]).replace('@2',e[1])+e[2],f)
  if 'x' in x: s=s.replace('u32 h) __asm__','u32 h) throw() __asm__')
  h=H.replace(E0,q).replace(RZ[0],z)
  if 's' in x: h=OPT['l'](h)
  J.append((s.replace(inc,h),'%d_%d_%d%d%s%d'%(fi,ei,qi,zi,x,di)))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print(r[:14]); print([x for x in r if x[0]<9000 and int(x[1].split(":")[1])>335][:24]); print(r[-1]); open(S+"/cz.cpp","w").write(J[r[0][2]][0])
