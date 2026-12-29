import sys; sys.path.insert(0,'tools'); from common import *; from classgen import *; import struct
o=Original()
a=int(sys.argv[1],16); n=int(sys.argv[2]); f=sys.argv[3]
rd=[getattr(o,x) for x in ('read','bytes','data','at') if callable(getattr(o,x,None))]
if not rd: print([x for x in dir(o) if x[0]!='_']); sys.exit()
b=rd[0](a,n*struct.calcsize(f)); print(list(struct.unpack('>%d%s'%(n,f),b)))
