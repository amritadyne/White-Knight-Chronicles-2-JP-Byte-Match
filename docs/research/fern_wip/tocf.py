import sys,struct; from common import Original
O=Original(); r2=0x1409670
for x in sys.argv[1:]:
    p=struct.unpack('>I',O.read(r2+int(x),4))[0]
    try: v=struct.unpack('>f',O.read(p,4))[0]
    except Exception: v=None
    print(x,hex(p),v, struct.unpack('>f',struct.pack('>I',p))[0])
