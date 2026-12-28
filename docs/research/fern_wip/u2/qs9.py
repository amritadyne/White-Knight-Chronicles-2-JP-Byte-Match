from qs7 import *
import sys
E='T e = a[i]; a[i] = a[j]; a[j] = e;'
b=R((E,'T& x = a[i]; T e = x; x = a[j]; a[j] = e;'))
lo,hi=int(sys.argv[1]),int(sys.argv[2]); r,Rr=sweep('00e045b8',[(d,b+Q)],lo,hi,1,0)
