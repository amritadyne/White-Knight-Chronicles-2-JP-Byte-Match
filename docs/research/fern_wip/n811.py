import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n810 import *; import mkpad
from n772 import DF
def pw(n,ai=0,ii=0,it=IW,s=0,w=0):
  t=wide(it,s,0); a='Ii_01030220 Tg_01030220::do_get_date'
  t=t.replace(a,DF+'static inline __attribute__((always_inline)) void pad_(u32 x) { '+mkpad.stm(n)+' }\n'+a,1).replace('  int o = date_order();\n','  pad_((u32)&f);\n  int o = date_order();\n')
  if ai: t=t.replace('  E peek() const','  __attribute__((always_inline)) E peek() const')
  if w: t=t.replace('  void inc() {','  void inc() { int q_ = got; '+''.join('q_ = q_ * %d + 1; '%(i+3) for i in range(w)))
  return t
if __name__=='__main__':
  J=[(pw(n,ai,w=w),'%d,%d,%d'%(ai,w,n)) for ai in (0,1) for w in (0,20) for n in range(*map(int,sys.argv[1:4]))]
  r=sc(J,A=AW,Y=YW); print(' '.join('%s:%d'%(x[1].split(':')[0],x[0]) for x in sorted(r,key=lambda x:(x[1].split(',')[:2],int(x[1].split(',')[2].split(':')[0])))))
