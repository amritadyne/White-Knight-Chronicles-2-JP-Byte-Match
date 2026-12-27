import re,itertools,bat; from clm import *
s=open(S+'/keep/hw_00b1bdb4.cpp').read(); s=re.sub(r'Tx\(\) \{.*?\} \};','Tx() { @@ } };',s); assert '@@' in s
V=[];N=[]
A=('m_16','m_28','m_40')
for cs in itertools.permutations((0,1,2)):
 for ps in itertools.permutations((0,1,2)):
  for ab in ((0,1),(1,0)):
   for cpos in (0,1,2):
    L=[]
    for i in range(3):
      p=['%s.i(%d);'%(A[ps[i]],x) for x in ab]; c='%s.i(2);'%A[cs[i]]
      p.insert(cpos,c); L+=p
    V.append(s.replace('@@',' '.join(L)));N.append(' '.join(L))
for cs in itertools.permutations((0,1,2)):
  for ps in itertools.permutations((0,1,2)):
   for ab in ((0,1),(1,0)):
    p=['%s.i(%d);'%(A[i],x) for i in ps for x in ab]; c=['%s.i(2);'%A[i] for i in cs]
    for L in (p+c,c+p): V.append(s.replace('@@',' '.join(L)));N.append(' '.join(L))
r,D=bat.score('00b1bdb4',V,fl=['-O2'])
for k in sorted(range(len(r)),key=lambda k:r[k])[:6]: print(r[k],N[k])
k=r.index(min(r)); bat.show('00b1bdb4',D[k],500); open(S+('/keep/hw_%s.cpp' if r[k] else '/gm/u2_%s.cpp')%'00b1bdb4','w').write(V[k])
