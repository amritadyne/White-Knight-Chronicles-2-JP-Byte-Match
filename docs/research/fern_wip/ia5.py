from hv1 import *
import re
def vz(b,m='v'):
  r=re.search(r'void rs\(int n, int s\) __asm__\("fn_(\w+)"\);',b); g=re.search(r'void rm\(int s\) __asm__\("fn_(\w+)"\);',b)
  if not r: return None
  T={'v':'void*','l':'unsigned long','f':'AB*'}[m]
  b=b.replace('struct AB {','struct AB; void rsf(%s a, int n, int s) __asm__("fn_%s"); void rmf(%s a, int s) __asm__("fn_%s"); struct AB {'%(T,r[1],T,g[1]),1)
  if m=='l': b=re.sub(r'const int o = cap\(\); if \(o < k\) \{ int c2 = 2 \* o; rs\(','const unsigned long a_ = (unsigned long)this; const int o = cap(); if (o < k) { int c2 = 2 * o; rsf(a_, ',b); b=b.replace('rm(sizeof','rmf((unsigned long)this, sizeof'); return b
  return b.replace(' rs(k < c2',' rsf(this, k < c2').replace(' rm(sizeof',' rmf(this, sizeof')
if __name__=='__main__':
  for a in ('00de1b38','00de6108','00f6ed18','00cdb170'):
    b=open(S+'/best/%s.cpp'%a).read(); init(a,b); J=[(b,'0')]+[(x,m) for m in 'vlf' for x in [vz(b,m)] if x]
    print(a); ev(J,out='hp/ia5_'+a)
