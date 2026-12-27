import re,itertools,bat; from clm import *
s=open(S+'/keep/hw_00b1bdb4.cpp').read(); s=re.sub(r'Tx\(\) \{.*?\} \};','Tx() { @@ } };',s); assert '@@' in s
V=[];N=[]
A=('m_16','m_28','m_40')
P=['%s.i(%d);'%(a,x) for a in A for x in (0,1)]
Q=['%s.i(%d);'%(a,x) for a in A for x in (1,0)]
bs=[]
for px in ('b = 0; a = 0;','a = 0; b = 0;'):
 for no in (0,1):
  for mem in (0,1):
   z=re.sub(r'Px\(\) \{[^}]*\}','Px() { %s }'%px,s)
   if no==0: z=z.replace('struct NO : NB { virtual void k(); NO() {} };\n','').replace('Tx : NO','Tx : NB')
   if mem: z=z.replace('Tx() { @@ }','Tx() { @@ } void ini() { @@ }').replace('Tx() { @@ }','Tx() {}').replace('new Tx;','new Tx; t->ini();')
   bs.append(z)
for z in bs:
 for pr in (P,Q):
  for cs in itertools.permutations(A):
   c=['%s.i(2);'%a for a in cs]
   for L in (pr+c,c+pr,pr[:2]+c[:1]+pr[2:4]+c[1:2]+pr[4:]+c[2:],pr[:2]+c[:1]+pr[2:]+c[1:],pr[:4]+c[:1]+pr[4:]+c[1:],pr[:4]+c[:2]+pr[4:]+c[2:],c[:1]+pr+c[1:],c[:1]+pr[:2]+c[1:2]+pr[2:4]+c[2:]+pr[4:]): V.append(z.replace('@@',' '.join(L)));N.append((bs.index(z),' '.join(L)))
r,D=bat.score('00b1bdb4',V,fl=['-O2'])
for k in sorted(range(len(r)),key=lambda k:r[k])[:10]: print(r[k],N[k])
k=r.index(min(r)); bat.show('00b1bdb4',D[k],500); open(S+('/keep/hw_%s.cpp' if r[k] else '/gm/u2_%s.cpp')%'00b1bdb4','w').write(V[k])
