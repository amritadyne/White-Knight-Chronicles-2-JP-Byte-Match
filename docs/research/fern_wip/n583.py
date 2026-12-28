import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n581 import *
b={x[1]:x[0] for x in J}['01000u']; from dual_c import comp
from sh import shape
def hog(k,m): return 'static inline u32 hog(u32 x) { %s return x; }\nu32 stub_hog(u32 x) { return %s; }\n'%(' '.join('x = x * %d + (x >> %d);'%(2*i+3,i%7+1) for i in range(m)),' + '.join('hog(x + %d)'%i for i in range(k)))
def w(k,m): i=b.index('typedef char E;'); return b[:i]+hog(k,m)+b[i:]
JJ=[(w(k,m),'%d/%d'%(k,m)) for m in (5,20,40) for k in (1,2,3,4,6,8,10,14,20,30)]
if __name__=='__main__':
  r=shape(a,sy,JJ,['-O2']); print([x[:2] for x in r][:30])
