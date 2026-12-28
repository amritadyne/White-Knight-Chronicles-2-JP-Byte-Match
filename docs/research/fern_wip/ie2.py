from ie1 import *; import gmk
gmk.FL[:]='-O2 -fno-strict-aliasing -fno-exceptions'.split()
if __name__=='__main__':
  s,l=mvd('00e5c8e4',I1,B1,secs=70,out='hp/ie2'); print(l); show(s,w=150); raw(s,n=0,m=30)
