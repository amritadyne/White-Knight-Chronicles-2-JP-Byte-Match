import os,re,glob
from dt75 import *

H=os.environ['S']+'/hkok/'
HD=open('include/wkc2_lock.h').read()
def strip(t):
  if '#ifndef WKC2_LOCK_H' in t:
    i=t.index('#ifndef WKC2_LOCK_H'); j=t.index('#endif\n',i)+7
    t=t[:i]+'#include "wkc2_lock.h"\n'+t[j:]
  return t
if __name__=='__main__':
  for f in sorted(glob.glob(H+'*.cpp'))+[OK+'00bdbba8.cpp']:
    a=os.path.basename(f)[:8]; t=strip(open(f).read())
    flags([] if a.startswith('00bd') else HK)
    res=[]
    for e in range(3):
      p=f'build/try/n{a}_{e}.cpp'; open(p,'w').write(t.replace('#include "wkc2_lock.h"\n',HD.replace(dt98.E0,dt98.ENT[e])))
      o=subprocess.run(['python3','tools/try.py',p]+([] if a.startswith('00bd') else HK),capture_output=True,text=True); res.append('M' if 'MATCH' in o.stdout else '-' if o.stdout else 'E')
    print(a,''.join(res))
