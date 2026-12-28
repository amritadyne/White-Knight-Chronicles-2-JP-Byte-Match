# qf.py ADDR LO HI op,loop,sw ...: fine sweep, stops at 0 and saves
from qt import *; import sys
a=sys.argv[1]; lo,hi=int(sys.argv[2]),int(sys.argv[3]); b=[]
for c in sys.argv[4:]:
    op,l,s=c.split(','); p,q=build(a,int(op),l,s)
    for x in range(lo,hi,160):
        with contextlib.redirect_stdout(io.StringIO()): r,R=sweep(a,[(p,q)],x,min(hi,x+160),1,0)
        k=min(range(len(r)),key=lambda i:r[i]); b.append((r[k],c,x+k))
        if r[k]==0:
            open(S+'/qs_%s.txt'%a,'w').write('%s %d\n'%(c,x+k)); open(S+'/qs_%s.cpp'%a,'w').write(PRE+p+''.join('extern int d%d;'%z for z in range(x+k))+'\n'+q)
            print(a,'EXACT',c,x+k,R[k][0],flush=True); sys.exit()
b.sort(); print(a,b[:4],flush=True)
