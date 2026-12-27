import re,os,glob,sys
sys.path.insert(0,'tools')
from classgen import *
S=os.environ['S']; lo,hi,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
m={int(x,16) for x in open(S+'/m_now.txt').read().split()}
m|={int(os.path.basename(f)[:8],16) for f in glob.glob(S+'/hkok/*.cpp') if re.match(r'[0-9a-f]{8}\.cpp',os.path.basename(f))}
for f in glob.glob(S+'/m*.body'): m|={int(x,16) for x in re.findall(r"F\('([0-9a-f]{8})'",open(f).read())}
fs=load_functions(); r=[]
for a,n in fs.items():
    n=n if isinstance(n,int) else n[0]
    if 0xc80000<=a<0x1000000 and lo<=n<hi and a not in m: r.append((n,a))
r.sort(); open(S+'/'+out,'w').write(''.join('%08x %d\n'%(a,n) for n,a in r)); print(len(r))
