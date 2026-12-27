# remaining Havok functions: rem.py MIN MAX -> addr size keepscore
import os,sys,glob
sys.path.insert(0,'tools'); from classgen import *
S=os.environ['S']; fs=load_functions()
M=set(l.strip().lower() for l in open(S+'/m_land10.txt')); M|={os.path.basename(p)[:8] for p in glob.glob(S+'/hkok/*.cpp')}; M|={l.split()[0] for l in open(S+'/hr.new') if l.strip()}
sc={}
for l in open(S+'/score.txt'):
    p=l.split(); sc[p[0]]=p[1]
K={os.path.basename(p)[3:11] for p in glob.glob(S+'/keep/hj_*.cpp')}
it=fs.items() if isinstance(fs,dict) else fs
lo,hi=int(sys.argv[1]),int(sys.argv[2]); R=[]
for x in it:
    a,n=(x[0],x[1]) if not isinstance(x,int) else (x,0)
    if isinstance(n,(tuple,list)): n=n[0]
    if 0xc80000<=a<0xffff00 and lo<=n<=hi and '%08x'%a not in M: R.append((n,'%08x'%a))
R.sort(); un=[r for r in R if r[1] not in K]
print(len(R),'left;',len(un),'without a draft'); print(' '.join('%s:%d'%(a,n) for n,a in un))
