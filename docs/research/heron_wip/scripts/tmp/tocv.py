import sys,struct
d=open('orig/EBOOT.elf','rb').read()
ph=struct.unpack('>Q',d[32:40])[0]; n=struct.unpack('>H',d[56:58])[0]
S=[struct.unpack('>IIQQQQQQ',d[ph+56*i:ph+56*i+56]) for i in range(n)]
def rd(a,k=4):
  for t,f,off,va,pa,fs,ms,al in S:
    if t==1 and va<=a<va+fs: return d[off+a-va:off+a-va+k]
fa=int(sys.argv[1],16)
# opd search
pat=struct.pack('>I',fa)
i=-1
while 1:
  i=d.find(pat,i+1)
  if i<0: break
  toc=struct.unpack('>I',d[i+4:i+8])[0]
  if 0x1300000<toc<0x1600000:
    for o in sys.argv[2:]: v=rd(toc+int(o)); print(hex(toc),o,v.hex(),struct.unpack('>f',v)[0])
    break
