import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n540; from n540 import *
z=open(S+'/z8.cpp').read()
m1='E* my() { return BUF <= m_r ? u.p : u.b; }'; c1='const E* my() const { return BUF <= m_r ? u.p : u.b; }'
print(z.count(m1), z.count(c1))
E0='T::mov(my() + off, my() + off + n, k - n);'
MM={'0':m1,'1':m1.replace('BUF <= m_r ? u.p : u.b','m_r < BUF ? u.b : u.p'),'2':m1.replace('BUF <= m_r','m_r >= BUF')}
CM={'0':c1,'1':c1.replace('BUF <= m_r ? u.p : u.b','m_r < BUF ? u.b : u.p'),'2':c1.replace('BUF <= m_r','m_r >= BUF')}
EE={'0':E0,'1':'T::mov(my() + off, my() + (off + n), k - n);','2':'E* d_ = my() + off; T::mov(d_, d_ + n, k - n);','3':'T::mov(my() + off, my() + n + off, k - n);'}
CS={'0':[],'1':[('n = Tr<E>::len(f1) + 1;','n = len2(f1) + 1;')],}
J=[]
for (mn,m),(cn,c),(en,e),tn,l_,dn in itertools.product(MM.items(),CM.items(),EE.items(),('2','5'),('0','1'),('1','2')):
  x=z.replace(c1,'@C').replace(m1,m).replace('@C',c).replace(E0,e); x=x.replace(re.search(r'#define TAIL (.*)',x).group(1),TT[tn]).replace(L0,LL[l_]).replace(DD,DV[dn])
  J.append((x,'_'.join((mn,cn,en,tn,l_,dn))))
r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:14]); open(S+'/z9.cpp','w').write(J[r[0][2]][0])
