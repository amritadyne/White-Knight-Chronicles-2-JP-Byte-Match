import sys,struct;sys.path.insert(0,'tools');from common import *
o=Original(); a=int(sys.argv[1],16); b=o.read(*OPD); T={struct.unpack('>I',b[i:i+4])[0]:struct.unpack('>I',b[i+4:i+8])[0] for i in range(0,len(b),8)}
r2=T.get(a) or [T[k] for k in sorted(T) if k<=a][-1]
for x in sys.argv[2:]:
    w=o.read(r2+int(x),4); print(x,w.hex(),struct.unpack('>f',w)[0])
