import sys,os,struct,glob; sys.path.insert(0,'tools')
import common
from common import load_functions
S=os.environ['S']; F=load_functions(); m=set(open(S+'/m_now.txt').read().split())|{os.path.basename(f)[:8] for f in glob.glob(S+'/hkok/*.cpp')}
d=open('orig/EBOOT.elf','rb').read()
ph=struct.unpack_from('>Q',d,32)[0]; n=struct.unpack_from('>H',d,56)[0]
seg=[struct.unpack_from('>IIQQQQ',d,ph+i*56) for i in range(n)]
def rd(a,l):
    for t,f,off,va,pa,fs in seg:
        if t==1 and va<=a<va+fs: return d[off+a-va:off+a-va+l]
def calls(a,l):
    b=rd(a,l); r=[]
    for i in range(0,l-3,4):
        w=struct.unpack_from('>I',b,i)[0]
        if w>>26==18:
            x=w&0x3fffffc
            if x&0x2000000: x-=0x4000000
            r.append((a+i+x,w&1))
    return r
if __name__=='__main__':
    want=set(int(x,16) for x in sys.argv[1:])
    for a,l in sorted(F.items()):
        c=[x for x,_ in calls(a,l) if x in want] if 0xae0000<=a<0xc80000 else []
        if c: print('%08x %d %s %s'%(a,l,'M' if '%08x'%a in m else '-',' '.join('%06x'%x for x in sorted(set(c)))))
