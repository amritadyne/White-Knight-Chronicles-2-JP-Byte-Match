import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n776 import *
AI=lambda t: t.replace('  E peek() const','  __attribute__((always_inline)) E peek() const')
if __name__=='__main__':
  import n780
  J=[(AI(ch('a','1','0',o,n)),o+'%03d'%n) for o in 'JKD' for n in range(360,900,12)]
  r=run(A,SY,J,['-O2']); print(' '.join('%s:%s'%(x[1],x[0]) for x in sorted(r,key=lambda x:x[1])))
  b=n780.calls(ch('a','1','0','J',0))[0]
  for o,n in (('J',480),('J',600),('D',400),('D',480),('D',600),('K',480)):
    c=n780.calls(AI(ch('a','1','0',o,n))); print(o,n,dict(c[0]-b),dict(b-c[0]))
