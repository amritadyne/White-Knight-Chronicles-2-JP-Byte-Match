import sys,os; sys.path.insert(0,'tools')
from common import load_functions
F=load_functions(); S=os.environ['S']; m=set(open(S+'/m_now.txt').read().split())
from tr1 import A
L=[(F[a],'%08x'%a) for a in F if (0xae88ac<=a<0xb8b000 or 0xc5f000<=a<0xc80000) and '%08x'%a not in m]
print(len(L),sum(x for x,_ in L)); L=[x for x in sorted(L) if x[1] not in A]
lo,hi=map(int,sys.argv[1:3]); print(' '.join('%s:%d'%(a,n) for n,a in L if lo<=n<=hi))
