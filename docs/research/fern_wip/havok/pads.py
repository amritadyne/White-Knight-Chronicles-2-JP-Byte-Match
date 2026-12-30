# pads.py ADDR FILE LO HI [STEP]: best number of dummy declarations in front (operand order of or/add chains, registers); result $S/hp/so_ADDR.cpp when exact
import os,sys; S=os.environ['S']
from multiprocessing import Pool
import gmk, swp
a,f,lo,hi=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); st=int(sys.argv[5]) if len(sys.argv)>5 else 1
t=swp.full(open(f).read()); mk='/*PAD*/'
if mk not in t:
  i=t.index('\n',t.rindex('#include'))+1; t=t[:i]+mk+t[i:]
def p(n): return t.replace(mk,(os.environ.get('PD','extern int pad%d;')+'\n')*1 if 0 else ''.join('extern int pad%d;'%k for k in range(n))+'\n')
def go(n):
  gmk.init(a,t); return swp.one(p(n)),n
if __name__=='__main__':
  best=(9e9,)
  with Pool(3) as q:
    for r,n in q.imap_unordered(go,range(lo,hi,st),16):
      s=swp.sc(r)
      if s<best[0]: best=(s,n,r); print(best,flush=True); open(S+'/pd_%s.cpp'%a,'w').write(p(n))
      if s==0: print('EXACT',n); open(S+'/hp/so_%s.cpp'%a,'w').write(p(n)); q.terminate(); break
