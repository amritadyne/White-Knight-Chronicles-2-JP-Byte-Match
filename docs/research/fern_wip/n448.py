import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n447; from n447 import *
import re
def im3(x,c,o):
  t=im2(x,c,o)
  t=t.replace('  Cx%s(const Li'%x,' Cx%s(const Li'%x).replace('Cx%s(const Li%s& i, sz n = 0) : Cb%s(n) { init(i); }'%(x,x,x),'Cx%s(sz n = 0) : Cb%s(n) { Li%s i(@ST); init(i); }'.replace('@ST','g_0122dc10' if c=='char' else 'g_0122dda8')%(x,x,x))
  t=re.sub(r'new Cx%s<E>\(Li%s\(\w+\)\)'%(x,x),'new Cx%s<E>'%x,t)
  t=t.replace('u32 z[52]','u32 z[%d]'%(36)); 
  if 'd' in o: t=t.replace('virtual ~Cb%s();'%x,'virtual ~Cb%s() {}'%x)
  if 'D' in o: t=t.replace('virtual ~Cx%s();'%x,'virtual ~Cx%s() {}'%x)
  return t
if __name__=='__main__':
  for x,c,a,m in (('_01025020','char','01025020','c'),('_01027748','wchar_t','01027748','w')):
    s='_ZN11Fb%sI%sE5imbueERK11Lc%s'%(x,m,x); J=[(im3(x,c,o),o) for o in ('n','ni','nid','nidD','nd')]
    r=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1]) for q in r],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/w59%s.cpp'%m,'w').write(J[r[0][2]][0])
