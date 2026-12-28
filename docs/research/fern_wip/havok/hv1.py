from gmk import *; import gmk; from hpre import H
import itertools
gmk.FL[:]='-O3 -fno-strict-aliasing -fno-exceptions'.split()
K='int cap() const'
def go(a,t,V=(),w=170,m=60,sh=1):
  init(a,t); J=[(t,'0')]
  for n,*ps in V:
    try: J.append((rp(*ps)(t),n))
    except KeyError as e: print('key',n,e)
  print('==',a); ev(J,out='hp/v_'+a,top=8); s=open(S+'/hp/v_%s.cpp'%a).read()
  if sh: show(s,w=w); raw(s,n=0,m=m)
  return s
A0='Ar() : d(0), n(0), c(0x80000000) {}'
def perms(): return [('ar%d'%i,(A0,'Ar() { %s }'%' '.join(p))) for i,p in enumerate(itertools.permutations(('d = 0;','n = 0;','c = 0x80000000;')))]
