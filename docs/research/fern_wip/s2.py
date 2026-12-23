import r3,itertools; from r3 import *
src=dict(F['00b1d394']); F.clear()
M=['virtual void v16(','virtual void lv(','virtual void en(','void fn_00ae4e2c(','void fn_00b23834(']
for f in ('f00','a00','b00','c00'):
  b=src[f]
  for n in range(32):
    t=b
    for i,m in enumerate(M):
      if n>>i&1: assert m in t or i in(1,2),m; t=t.replace(m,m.replace('void','int'))
    F.setdefault('00b1d394',[]).append((f[0]+str(n),t))
if __name__=='__main__': main()
