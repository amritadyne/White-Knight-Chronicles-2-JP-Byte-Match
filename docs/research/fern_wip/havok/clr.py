import struct,sys,re,bisect
d=open('orig/EBOOT.elf','rb').read(); ph=struct.unpack('>Q',d[32:40])[0]; n=struct.unpack('>H',d[56:58])[0]
t=[struct.unpack('>IIQQQQ',d[ph+56*i:ph+56*i+40]) for i in range(n)]; t,f,off,va,pa,fs=[x for x in t if x[0]==1][0]
want={int(a,16):a for a in sys.argv[1:]}
import os; S=os.environ['S']; done=set(open(S+'/m_new.txt').read().split()); um={l.split()[0] for l in open(S+'/um.txt')}
al=sorted(int(a,16) for a in done|um if re.match('[0-9a-f]{8}$',a))
for q in range(0xa00000,0x1060000,4):
  w=struct.unpack_from('>I',d,off+q-va)[0]
  if w>>26 in(18,) :
    s=w&0x3fffffc; s-=(1<<26) if s>>25 else 0
    if q+s in want:
      o=al[bisect.bisect_right(al,q)-1]; print(want[q+s],'<-','%08x'%o,'matched' if '%08x'%o in done else 'OPEN')
