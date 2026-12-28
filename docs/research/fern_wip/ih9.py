import sys,io
_o=sys.stdout; sys.stdout=io.StringIO()
exec(open(S+'/ih7.py').read().split('R=ev(')[0]) if 0 else None
import os; S=os.environ['S']; exec(open(S+'/ih7.py').read().split('R=ev(')[0]); sys.stdout=_o
import gmk
CS='struct Ca { const void* a; const void* b;'

J=[]
body=''.join((s1,s2,s3,s4))
import re as _r
def tmp(x,k):
  m=_r.search(r'Hd h%d\(c, ("[^"]*")\); '%k,x); y=x.replace(m[0],'').replace('ms(h2, e.m)','ms(Hd(c, "declaredMembers"), e.m)')
  return y.replace('h%d.'%k,'Hd(c, %s).'%m[1])
pr2=pre.replace('Ca c(p, g_cls);','const Ca& c = Ca(p, g_cls);')
for m in range(16):
  A=[tmp(x,k+1) if m>>k&1 else x for k,x in enumerate((s1,s2,s3,s4))]
  for pn,pp in (('n',pre),('t',pr2)):
    J.append((b.replace(fr_,pp+''.join(A)+post),('tmp',m,pn)))
    J.append((b.replace(fr_,pp.replace('Ca c(','Ca c(')+' { '+''.join(A)+' } '+post),('tmpb',m,pn)))
K=[]
for s,n in J:
  for q,x in (('8',''),('16',' int c, d;'),('12',' int c;')): K.append((s.replace(CS,CS+x),n+(q,)))
def sl(O):
  # slots: raw list of addi rX,r1,N in the preheader order
  return tuple(int(m[1]) for l in O[:60] for m in [re.match(r'addi r\d+,r1,(\d+)$',l)] if m)
from collections import defaultdict; D=defaultdict(list)
print('T',sl(gmk.TG))
def f(j):
  try: O=O_(j[0])
  except Exception: O=None
  return (cnt(gmk.NT,nz(O)),cnt(gmk.TG,O),sl(O),j[1]) if O else (9999,9999,(),j[1])
with ThreadPoolExecutor(4) as p: R=sorted(p.map(f,K),key=lambda r:(r[0]+r[1],str(r[3])))
for r in R[:12]: print(r)
for r in R: D[r[2]].append(r[3])
print(len(D)); print([ (k,v[:2]) for k,v in D.items()][:14])
k=R[0][3]; open(S+'/hp/ih9.cpp','w').write([s for s,n in K if n==k][0])
