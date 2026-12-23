# list unmatched (big.t + small) functions calling given targets
import os,struct,sys
S=os.environ['S']; tg={int(x,16) for x in sys.argv[1:]}
d=open('orig/EBOOT.elf','rb').read()
ph=struct.unpack('>Q',d[32:40])[0]; n=struct.unpack('>H',d[56:58])[0]
seg=[struct.unpack('>IIQQQQQQ',d[ph+i*56:ph+i*56+56]) for i in range(n)]
def rd(a,s):
    for t,f,o,v,p,fs,ms,al in seg:
        if t==1 and v<=a<v+fs: return d[o+a-v:o+a-v+s]
import re
done=set(f[:-4] for f in os.listdir(S+'/hkok'))|set(open(S+'/m_now.txt').read().split())
fn=[]
for l in open('/home/user/land/build/c1.log'):
    m=re.match(r'\s*([0-9a-f]{8})\s',l) or re.match(r'\S+\s+([0-9a-f]{8})\b',l)
    if m: fn.append(m.group(1))
