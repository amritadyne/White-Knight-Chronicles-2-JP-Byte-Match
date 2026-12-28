import os,re,bat; from swd import *
from multiprocessing.pool import ThreadPool
T=bat.target('00bb3d74'); g=lambda L:[re.sub(r'\br\d+\b','r',x) for x in L]
def sig(L):
  a=[i for i,x in enumerate(L) if re.match(r'lwz r\d+,0\(r3\d\)',x)]; b=[i for i,x in enumerate(L) if re.match(r'lwz r\d+,56\(r3\d\)',x)]
  return ' '.join(n for _,n in sorted([(i,'A') for i in a]+[(i,'B') for i in b]))
print('T',sig(T))
def go(J,f=['-O2']):
  def o(k):
    try: r=compf('_ZN10W_00bb3d74D1Ev',9100+k,J[k][0],f)
    except Exception: return None
    return (sig(r[1]),bat.sc(T,r[1]),J[k][1]) if r and r!='x' else None
  R=[x for x in ThreadPool(3).map(o,range(len(J))) if x]; D={}
  for s,c,t in R: D.setdefault(s,[]).append((c,t))
  for s in D: print(s,'|',len(D[s]),sorted(D[s])[:4])
