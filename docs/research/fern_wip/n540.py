import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n538; from n538 import *
DV.update({'2b':'Bs<E> s1; u32 n2 = l2 - f2; Bs<E> s2; u32 n1 = l1 - f1;','2c':'u32 n2, n1; Bs<E> s1, s2; n2 = l2 - f2; n1 = l1 - f1;','2d':'u32 n1, n2; Bs<E> s1, s2; n2 = l2 - f2; n1 = l1 - f1;','2e':'u32 n; u32 n1, n2; Bs<E> s1, s2; n2 = l2 - f2; n1 = l1 - f1;','2f':'u32 n; Bs<E> s1, s2; u32 n2 = l2 - f2; u32 n1 = l1 - f1;'})
TT.update({'3':'{ int k = n2 - n1; return k == 0 ? 0 : n2 > n1 ? -1 : 1; }','4':'{ int k = n1 - n2; return k == 0 ? 0 : n2 > n1 ? -1 : 1; }','5':'{ u32 k = n2 - n1; return k == 0 ? 0 : n1 < n2 ? -1 : 1; }'})
LL.update({'2':'return n1 < n2 ? -1 : n2 != n1;','3':'return n2 > n1 ? -1 : n1 != n2;'})
F={'0':[],'1':[('0 < n1 && 0 < n2;','0 < n2 && 0 < n1;')],'2':[('for (; 0 < n1 && 0 < n2; )','while (0 < n1 && 0 < n2)')]}
J=[]
for hn,(tn,t),(dn,d),(l_,l),(fn,f) in itertools.product(('010','110'),TT.items(),DV.items(),LL.items(),F.items()):
  x=b.replace(cur,t).replace(DD,d).replace(L0,l).replace(inc,HH[hn])
  if dn in '2e2f' and len(dn)==2 and dn in('2e','2f'): x=x.replace('int a; u32 n; for','int a; for')
  for p,q in f: x=x.replace(p,q)
  J.append((x,'_'.join((hn,tn,dn,l_,fn))))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:14]); open(S+'/z9.cpp','w').write(J[r[0][2]][0])
