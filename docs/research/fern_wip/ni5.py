import sys,os,itertools,re,random
import ng5; from ng5 import *
import ni2,ni3
from ni2 import f1
from ni3 import T
F.clear()
from mam import main
C('00b82aa4','v',*ni2.P[24:25]); z=body(F['00b82aa4'][0][1]); F.clear()
random.seed(5)
def ca(x): 
  r=random.random(); return '(u32)(%s)'%x if r<.25 else '(int)(%s)'%x if r<.35 else '(%s)'%x
def tree(l):
  if len(l)==1: return ca(l[0]) if random.random()<.4 else l[0]
  k=random.randint(1,len(l)-1) if random.random()<.5 else len(l)-1
  return ca('%s | %s'%(tree(l[:k]),tree(l[k:])))
P=[]
for n in range(1700):
  r=random.random()
  g=[['(t->loc + 1)','8','(t->fmt << 8)'],['(t->cube << 2)','(t->dim << 4)','(t->mip << 16)']]
  if r<.5:
    if random.random()<.3: g.reverse()
    e='%s | %s'%(tree(g[0]),tree(g[1]))
  elif r<.75: e=tree(['(t->loc + 1)','8','(t->fmt << 8)','(t->cube << 2)','(t->dim << 4)','(t->mip << 16)'])
  else:
    l=T[:]; random.shuffle(l); e=tree(l)
  if random.random()<.3: e=e.replace('t->loc + 1','(u8)(t->loc + 1)')
  P.append(z.replace(f1[0],e))
C('00b82aa4','v',*P)
if __name__=='__main__': main()
