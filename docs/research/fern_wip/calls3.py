# calls3.py MAX callee...  remaining family functions that call all callees; skips hkok
import re,os,sys,glob
from chain import words,FS
S=os.environ['S']; done=set(re.findall(r'[0-9a-f]{8}',open(S+'/m_now.txt').read()))|{os.path.basename(f)[:8] for f in glob.glob(S+'/hkok/*.cpp')}; o=[]
W=set(sys.argv[2:])
for a,s in FS.items():
    if not (0xae88ac<=a<0xb8b000 or 0xc5f000<=a<0xc8a000) or '%08x'%a in done or s>int(sys.argv[1]): continue
    w=words(a,s//4); c=set()
    for i,x in enumerate(w or ()):
        if x>>26==18 and x&3==1:
            t=x&0x3fffffc; t-=0x4000000 if t&0x2000000 else 0; c.add('%x'%(a+4*i+t))
    if W<=c and c&{'b2df78','b2decc','b2e000','b2e4dc','b2e380','b2f4a0','b2e6fc'}: o.append((s,'%08x'%a,len(c)))
o.sort(); print(len(o)); print(' '.join('%s:%d'%(b,a) for a,b,c in o))
