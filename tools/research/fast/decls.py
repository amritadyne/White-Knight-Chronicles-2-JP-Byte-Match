# decls.py ADDR FILE LO HI STEP FLAGS...: the number of unused `extern int` declarations before a function (GCC 4.1 visits variables in declaration-number order)
import sys,os,bat,collections
a,f,lo,hi,st=sys.argv[1:6]; fl=sys.argv[6:]
z=open(f).read(); Q=list(range(int(lo),int(hi),int(st)))
r,D=bat.score(a,[''.join('extern int zz%d;'%i for i in range(q))+'\n'+z for q in Q],n=1,w=2,fl=fl); d=collections.defaultdict(list)
for q,x in zip(Q,r): d[x].append(q)
print(a,[(k,d[k][:12]) for k in sorted(d)][:4]); m=r.index(min(r)); bat.show(a,D[m],700)
if r[m]==0: print('EXACT at',Q[m])
