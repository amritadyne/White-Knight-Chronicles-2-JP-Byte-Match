from dt75 import *
from norm import strip
import glob
H=os.environ['S']+'/hkok/'
L='#include "wkc2_lock.h"\n'
if __name__=='__main__':
  flags(HK)
  for f in glob.glob(H+'*.cpp'):
    t=strip(open(f).read()); open(f,'w').write(t)
    p='build/try/nn.cpp'; open(p,'w').write(t)
    o=subprocess.run(['python3','tools/try.py',p]+HK,capture_output=True,text=True).stdout
    if 'MATCH' not in o: print('no',f[-12:],o[:80])
  import re
  a='00cab518'; r=sweep(a,[('0',L+'struct T : HkLock { int w; };\nextern "C" int fn_00cab518(T* t) { t->lock(); return t->w; }\n'+A%(a,a)),('1',L+'struct T : HkLock { int w; int g() { lock(); return w; } };\nextern "C" int fn_00cab518(T* t) { return t->g(); }\n'+A%(a,a))],1); show(a,r[0][2],30)
  a='00cba620'; it=[]
  for b in ('int f = 1; if (r->a != -47) { HkLock* l = G; l->lock(); f = r->a == (int)fn_00cb70b0(); l->unlock(); } return f;','if (r->a == -47) return 1; G->lock(); int f = r->a == (int)fn_00cb70b0(); G->unlock(); return f;','if (r->a == -47) return true; HkLock* l = G; l->lock(); bool f = r->a == (int)fn_00cb70b0(); l->unlock(); return f;','if (r->a == -47) return true; HkLock* l = G; l->lock(); bool f = (int)fn_00cb70b0() == r->a; l->unlock(); return f;','if (r->a == -47) return true; HkLock* l = G; l->lock(); int id = (int)fn_00cb70b0(); bool f = r->a == id; l->unlock(); return f;'):
   for rt in ('int','bool'):
    it.append((rt+b[:44],L+'struct R { int a; s16 n; u16 k; };\nextern HkLock* G;\nextern "C" '+rt+' fn_'+a+'(R* r) { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  from dt96 import TL,OO,INs,L as LL
  sub=lambda s:s.replace('K','0x23DF4554').replace('V','tls_00c924ac_0')
  a='00c924ac'; it=[(str(i),LL+TL+OO(sub(x),'')+'extern "C" void fn_00c924ac() { '+w+' }\n'+A%(a,a)) for i,x in enumerate(INs) for w in ('G->in();',)]
  r=sweep(a,it,3); show(a,r[0][2],40)
