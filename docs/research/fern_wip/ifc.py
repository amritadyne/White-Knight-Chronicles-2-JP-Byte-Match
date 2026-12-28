import sys,io,os,re; S=os.environ['S']; exec(open(S+'/if8.py').read().split('V={}')[0])
import gmk,itertools
from concurrent.futures import ThreadPoolExecutor
fits=[('val',b,'fit(n - 1, P, K, 0, p, tol, nn, U, Q);')]+[('in%d'%i,r,'{ %s fit(n - 1, P, T_, 0, p, tol, nn, U, Q); }'%z) for i,z in enumerate(('Az<float> T_(K);','Az<float> T_; T_ = K;'))]
fits+=[('ret',b.replace('void fit(','int fit(').replace('float tol, int& nn','float tol, int* nn'),'fit(n - 1, P, K, 0, p, tol, &nn, U, Q);')]
J=[]
for nm,x,G in fits:
  for pos in range(7):
    for br in range(1,8):  # blocks around: bit0 before K, bit1 before Q, bit2 before U
      nn=lambda k:' int nn; ' if pos==k else ''
      o=lambda k:'{ ' if br>>k&1 else ''
      s=nn(0)+'Az<Fv> P(n); '+nn(1)+o(0)+'Az<float> K(n); '+nn(2)+mid+nn(3)+o(1)+'Az<Fv> Q; '+nn(4)+o(2)+'Az<float> U; '+nn(5)
      if pos==6: s+='{ int nn; '+G+tail+' }'
      else: s+=G+tail
      s+=' }'*bin(br).count('1')
      J.append((x[:x.index('void wfit(')]+head+s+' }\n'+x[x.index('// as .'):],(nm,pos,br)))
def f(j):
  O=O_(j[0])
  if not O: return (999,999,None,j[1])
  q=dict((m[1],m[2]) for l in O for m in [re.match(r'addi r(4|5|0|9|10),r1,(\d+)',l)] if m); return cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),tuple(q.get(k) for k in ('4','5','0','10')),j[1]
with ThreadPoolExecutor(4) as p: R=list(p.map(f,J))
from collections import defaultdict; D=defaultdict(list)
for r in R: D[r[2]].append(r[3])
for k,v in D.items(): print(k,len(v),v[:4])
R.sort(key=lambda r:r[:2]); print(R[:4]); k=R[0][3]; open(S+'/hp/ifc.cpp','w').write([j[0] for j in J if j[1]==k][0])
print('-----')
for r in R:
  if r[2]==('156','168','144','132'): print(r[:2],r[3])
k=[r[3] for r in R if r[2]==('156','168','144','132')][0]; s=[j[0] for j in J if j[1]==k][0]; open(S+'/hp/ifc.cpp','w').write(s); show(s); raw(s,n=0,m=30)
