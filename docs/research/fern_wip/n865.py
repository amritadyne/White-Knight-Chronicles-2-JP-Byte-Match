import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n863 import *
hdr=open('include/wkc2_xstring.h').read()
def H(*p):
  def h(t):
    x=hdr
    for a,b in p:
      if a in x: x=x.replace(a,b)
      else: assert a in t,a; t=t.replace(a,b)
    return t.replace('#include "wkc2_xstring.h"',x)
  return h
import re
mv=[l for l in hdr.split('\n') if 'fn_00b9148c(' in l and 'extern' in l][0]; ms=[l for l in hdr.split('\n') if 'fn_00b9c180(' in l and 'extern' in l][0]
xl=[l for l in hdr.split('\n') if 'xlen()' in l and 'fn_' in l][0]
th=lambda l:(l,l.replace(');',') throw();',1))
print(mv,ms,xl)
E={'0':H(),'mv':H(th(mv)),'ms':H(th(ms)),'mvms':H(th(mv),th(ms)),'nl':H(('lcv_@() throw()','lcv_@()')),'nc':H(('cspn_@(const char* s, const char* t) throw()','cspn_@(const char* s, const char* t)')),'nm':H(('u32 n) throw() __asm__("fn_00b90d7c")','u32 n) __asm__("fn_00b90d7c")'))}
if __name__=='__main__':
  J=[(fp(J0,0,V[p],E[e]),p+e) for e in E for p in ('0','psg')]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
