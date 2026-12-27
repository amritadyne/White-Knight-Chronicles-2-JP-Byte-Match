from rf1 import *
import tryd,re,itertools
s=open(S+'/u2/f978_c.cpp').read(); V=[];N=[]
Q=['','const','volatile','const volatile']; MG={'':'','const':'K','volatile':'V','const volatile':'VK'}
def ok(a,b): return all(w in b for w in a.split())
T=[t for t in itertools.product(Q,repeat=3) if ok(t[0],t[1]) and ok(t[1],t[2]) and 'volatile' in t[2]]
CM=['this != &o','&o != this','(const volatile Rf*)this != &o','(u32)this != (u32)&o','(u32)&o != (u32)this','(void*)this != (void*)&o','(const void*)this != (const void*)&o']
for t in T:
 for c in CM:
  if c.startswith('(const volatile') and t[2]!='const volatile': continue
  x=re.sub(r'Bs\( Rf& s',lambda m:'Bs(%s Rf& s'%t[0],s); x=x.replace('void st( Rf& s','void st(%s Rf& s'%t[1]).replace('Bs::st( Rf& s','Bs::st(%s Rf& s'%t[1]).replace('ass(volatile Rf& o)','ass(%s Rf& o)'%t[2]).replace('this != &o',c).replace('._ZN2BsC1ER2Rfjj','._ZN2BsC1ER%s2Rfjj'%MG[t[0]])
  V.append(x); N.append((t,c))
r=tryd.score('00b2f978',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],r[i][0],r[i][1]); open(S+'/u2/f978_d.cpp','w').write(V[i])
W=[]
for v in V:
  a=v.index('\nBs::Bs('); W.append(re.sub(r'// as.*','',v[:a]).replace('inline void Bs::st','void Bs::st')+'\n// as ._ZN2Bs2stER%s2Rfjj 00b2f5a8\n'%MG[N[V.index(v)][0][1]])
r=tryd.score('00b2f5a8',W,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],r[i][0],'; '.join(r[i][1])[:1500]); open(S+'/u2/f5a8_d.cpp','w').write(W[i])
