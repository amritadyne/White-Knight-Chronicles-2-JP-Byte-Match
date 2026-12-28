from gmk import *
from collections import Counter
def nrm(x): return re.sub(r'\br\d+\b','r',re.sub(r'\s+',' ',re.sub(r'>.*','>',x.strip())))
def ms(s):
  try: O=O_(s)
  except Exception: O=None
  if not O: return 9999,0,0
  a,b=Counter(map(nrm,T_())),Counter(map(nrm,O))
  return sum(((a-b)+(b-a)).values()),len(O),cnt(nz(T_()),nz(O))
def evm(J,top=10,out='evm'):
  with ThreadPoolExecutor(4) as p: R=list(p.map(lambda j:ms(j[0]),J))
  d=defaultdict(list)
  for r,j in zip(R,J): d[r].append(j[1])
  for k in sorted(d)[:top]: print(k,len(d[k]),d[k][:8])
  b=min(range(len(R)),key=lambda i:R[i]); open(S+'/'+out+'.cpp','w').write(J[b][0]); return J[b][0]
def msd(s):
  a,b=Counter(map(nrm,T_())),Counter(map(nrm,O_(s))); print('-',dict(a-b)); print('+',dict(b-a))
