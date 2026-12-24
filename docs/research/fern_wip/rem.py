import sys,os,glob; sys.path.insert(0,'tools')
from common import load_functions
F=load_functions(); S=os.environ['S']; m=set(open(S+'/m_now.txt').read().split())|{os.path.basename(f)[:8] for f in glob.glob(S+'/hkok/*.cpp')}
lo,hi=map(int,sys.argv[1:3]); R=[(0xae88ac,0xb8b000),(0xc5f000,0xc80000)]
L=sorted((F[a],'%08x'%a) for a in F if any(x<=a<y for x,y in R) and '%08x'%a not in m and lo<=F[a]<=hi)
print(len(L),sum(n for n,_ in L)); print(' '.join('%s:%d'%(a,n) for n,a in L))
