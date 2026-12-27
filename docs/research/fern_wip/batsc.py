import bat,os,glob,re,sys
from concurrent.futures import ThreadPoolExecutor as E
S=os.environ['S']; L=set(open(S+'/m_now.txt').read().split())|{re.search(r'([0-9a-f]{8})\.cpp',p)[1] for p in glob.glob(S+'/gm/*.cpp') if re.search(r'([0-9a-f]{8})\.cpp',p)}
A={}
for p in glob.glob(S+'/keep/bat_*.cpp')+glob.glob(S+'/keep/ty_*.cpp')+glob.glob(S+'/keep/au_*.cpp'):
  a=p[-12:-4]
  if a in L or not re.fullmatch('[0-9a-f]{8}',a): continue
  A.setdefault(a,[]).append(p)
def f(a):
  b=(999,)
  for fl in (['-O3'],['-O2']) if a<'00b8b000' else (['-O3','-fno-strict-aliasing','-fno-exceptions'],):
    try: r,_=bat.score(a,[open(p).read() for p in A[a]],fl=fl)
    except Exception: continue
    m=min(r); b=min(b,(m,fl[0],os.path.basename(A[a][r.index(m)])))
  return a,b
with E(4) as x: R=list(x.map(f,sorted(A)))
R=[r for r in R if r[1][0]<999]; R.sort(key=lambda r:r[1][0])
open(S+'/batsc.txt','w').write('\n'.join('%s %s'%(a,' '.join(map(str,b))) for a,b in R)); print(len(R)); print(' '.join('%s:%d'%(a,b[0]) for a,b in R if b[0]<=20))
