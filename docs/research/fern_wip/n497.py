import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n496; from n496 import *
b0=n496.b; J=[]
D={'ns':[],'inl':[('  static void q(Tr*','  static inline void q(Tr*')],'free':[('  static void q(Tr*','  static __attribute__((always_inline)) void q(Tr*')],
 'tpl':[('struct Tr { ','template <class X> struct Tr { '),('void Tr::q(Tr* t','template <class X> void Tr<X>::q(Tr* t')]}
for (dn,d),i in itertools.product(D.items(),range(3)):
  t=b0+W.replace('@B',Bs[i])
  if dn=='tpl': t=t.replace('Tr::q((Tr*)','Tr<int>::q((Tr<int>*)')
  t=ap(t,d) if dn!='tpl' else ap(t,d)
  J.append((t,dn+str(i)))
s='_ZNK2Tx5queryERK2BxR2ArI2KtE'
r=run('01023df0',s,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:200] if z_[0]>9000 else '') for z_ in r][:32]); open(S+'/w89.cpp','w').write(J[r[0][2]][0])
for sy in (SY2,'_ZN2TrIiE1qEPS0_PK2NdPK2PrRK2V4SA_RK2BxR2ArI2KtE'):
  r=run('01022dc8',sy,J,HK); print([(z_[0],J[z_[2]][1]) for z_ in r])
