import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n551 import *
Z='__SIZE_TYPE__'
J=[]
for (fi,f),(ei,e),rt,ct,cn,kt in itertools.product([(i,F3[i]) for i in (0,1,2,9)]+[(20,F[0]),(21,F[3]),(22,F[5])],[(i,EE[i]) for i in (0,3)],('u32',Z,'int'),('u32',Z,'int'),('u32',Z,'int'),('u32',Z,'int')):
  if kt!='u32' and 'u32 k' not in f: continue
  g=f.replace('u32 k',kt+' k')
  s=P0%(D[0].replace('u32 c',cn+' c'),LL[0].replace('@1',e[0]).replace('@2',e[1])+e[2],g)
  s=s.replace('static inline u32 lxfrm(','static inline %s lxfrm('%rt).replace('  u32 c; Bs<E> s;','  %s c; Bs<E> s;'%ct)
  J.append((s.replace(inc,OPT['l'](H)),'%d_%d_%s%s%s%s'%(fi,ei,rt[0],ct[0],cn[0],kt[0])))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print(r[:14]); print([x for x in r if x[0]<9000 and int(x[1].split(":")[1])>335][:24]); print(r[-1]); open(S+"/cz.cpp","w").write(J[r[0][2]][0])
