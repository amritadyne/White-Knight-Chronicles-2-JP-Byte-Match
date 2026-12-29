# words.py ADDR N : N big-endian words of the ELF's data at ADDR
import struct,sys
d=open('orig/EBOOT.elf','rb').read(); a=int(sys.argv[1],16); n=int(sys.argv[2])
po,=struct.unpack('>Q',d[32:40]); pn,=struct.unpack('>H',d[56:58])
for i in range(pn):
    t,f,o,v,p,fs,ms,al=struct.unpack('>IIQQQQQQ',d[po+56*i:po+56*i+56])
    if t==1 and v<=a<v+ms:
        b=d[o+a-v:o+a-v+4*n] if a-v<fs else b''; b=b.ljust(4*n,b'\0')
        print(' '.join(x.hex() for x in (b[4*k:4*k+4] for k in range(n)))); break
