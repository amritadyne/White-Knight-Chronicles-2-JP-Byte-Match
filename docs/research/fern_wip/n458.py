import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n457 import *
import re
J=[]; K=[]
def mk1(n,f): 
  t=f(b); J.append((t,n)); J.append((D['d1'](t),n+'+d1')); K.append((noL(t),n))
def th(*names):
  def f(t):
    for n in names:
      t,k=re.subn(r'(\b%s\([^()]*\))(\s*;)'%n,r'\1 throw()\2',t); 
      if not k: print('no',n)
    return t
  return f
T={'lk':('fn_00b97664',),'ul':('fn_00b975e8',),'lu':('fn_00b97664','fn_00b975e8')}
for n,v in T.items(): mk1(n,th(*v))
mk1('lkm',lambda t:t.replace('Lk@(int i)'.replace('@',X),'Lk@(int i) throw()'.replace('@',X)).replace('~Lk@()'.replace('@',X),'~Lk@() throw()'.replace('@',X)))
mk1('ads',lambda t:t.replace('void ads() __asm__','void ads() throw() __asm__'))
mk1('clr',lambda t:t.replace('void clear(u32 s, bool r) __asm__','void clear(u32 s, bool r) throw() __asm__'))
mk1('init',lambda t:t.replace('void init(Sb@<E>* s, bool x) __asm__'.replace('@',X),'void init(Sb@<E>* s, bool x) throw() __asm__'.replace('@',X)))
mk1('sync',lambda t:t.replace('virtual int sync();','virtual int sync() throw();'))
r=run('00bafa54','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(z[0],J[z[2]][1]) for z in r])
r=run('00baf094','_ZN10W_00bafa54D2Ev',K,['-O2']); print([(z[0],K[z[2]][1]) for z in r])
