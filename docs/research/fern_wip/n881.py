import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n880 import *; from lpc import lpc
for k in range(0,12,2):
  ex=''.join(' xx = (xx ^ %d) + 7;'%(i*3+5) for i in range(k))
  def f(t):
    t=R((IS,IS+'     '+ex+'\n'),('  char pt[3];','  char pt[3]; u32 xx = 0;'),('  io.width(0);','  io.width((int)xx);'))(t)
    return spl(1)(V['psg'](t))
  s=fp(OA,31,f); print(k,lpc(s)[:2])
