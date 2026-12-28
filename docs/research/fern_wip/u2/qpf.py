import sys; AV=sys.argv[1:]; sys.argv=['x']
from qa import *
a,op,fo,k,st=AV; R=run(a,op,fo,int(k),range(0,1021,int(st))); R.sort(key=lambda x:x[1]); o=[]
for v,n in R:
    if o and o[-1][0]==v: o[-1][2]=n
    else: o.append([v,n,n])
print(a,fo,[(v,'%d-%d'%(x,y)) for v,x,y in o])
