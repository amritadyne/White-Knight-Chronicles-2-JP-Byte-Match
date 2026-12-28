import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n887 import *
B0=lambda t:ZN(DP['i'](V['psg'](t)))
PQ=R((PP,PV['i']))
J=[]
for n in (1,11,21,25,28,31,34,41,51): J.append((cc(hsrc('my1',lambda t:PQ(B0(t)),n)),'n%d'%n))
def ed(*p): 
  def f(t):
    for a,b in p:
      assert a in t,a
      t=t.replace(a,b)
    return t
  return f
EV={'e1':(("  const E e0 = mk('0', cv);\n  Bs<char> gs;"),),
}
s0=PQ(B0(open(S+'/n860.py').read())) if 0 else None
import re as _r
s=fp(OA,31,lambda t:PQ(B0(t))).replace('"wkc2_xstring.h"','"%s/hv/my1.h"'%S); s=cc(s)
L=[l for l in s.split('\n')]
i=[k for k,l in enumerate(L) if '::fput(' in l and l.endswith('{')][0]
print('\n'.join(L[i:i+12]))
def pm(order):
  x=L[:]; blk=L[i+1:i+7]; 
  for a,b in enumerate(order): x[i+1+a]=blk[b]
  return '\n'.join(x)
import itertools
print(L[i+1:i+7])
