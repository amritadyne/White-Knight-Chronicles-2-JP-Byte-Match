import sys,io,os,re; S=os.environ['S']; exec(open(S+'/if8.py').read().split('V={}')[0])
import gmk,itertools
from concurrent.futures import ThreadPoolExecutor
_c=[0]
def pad(k):
  _c[0]+=1; return ' '.join('typedef int t%d_%d;'%(_c[0],i) for i in range(k))+' '
G='fit(n - 1, P, K, 0, p, tol, nn, U, Q);'
J=[]
for a,b_,c,d,e in itertools.product((0,1,2,3),repeat=5):
  for o in (0,1):
    bd=pad(a)+'Az<Fv> P(n); '+pad(b_)+'Az<float> K(n);'+pad(c)+mid+(' int nn; ' if o else '')+'Az<Fv> Q; '+pad(d)+'Az<float> U; '+('' if o else 'int nn; ')+pad(e)+G+tail
    J.append((b[:b.index('void wfit(')]+head+bd+' }\n'+b[b.index('// as .'):],(a,b_,c,d,e,o)))
import random; random.seed(3); random.shuffle(J)
def f(j):
  O=O_(j[0]); q=dict((m[1],m[2]) for l in O for m in [re.match(r'addi r(4|5|0|9|10),r1,(\d+)',l)] if m); return cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),tuple(q.get(k) for k in ('4','5','0','10')),j[1]
with ThreadPoolExecutor(4) as p: R=list(p.map(f,J[:700]))
from collections import Counter
print(Counter(r[2] for r in R).most_common(12)); R.sort(key=lambda r:r[:2]); print(R[:4]); k=R[0][3]; open(S+'/hp/ifb.cpp','w').write([j[0] for j in J if j[1]==k][0])
