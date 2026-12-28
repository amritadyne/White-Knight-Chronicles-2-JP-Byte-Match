# qrr.py: round robin over $S/qrr.txt lines "ADDR op,loop,sw"; chunks of 80 counts; state in qrr_state.txt; exact ones saved
from qt import *; import time
P_=S+'/qrr_state.txt'; st={}; best={}
if os.path.exists(P_):
    for l in open(P_):
        a,c,n,b,at=l.split(); st[a,c]=int(n); best[a,c]=(int(b),int(at))
t0=time.time(); LIM=float(os.environ.get('LIM','3000'))
while time.time()-t0<LIM:
    L=[l.split()[:2] for l in open(S+'/qrr.txt') if l.strip() and not os.path.exists(S+'/qs_%s.txt'%l.split()[0])]
    if not L: break
    a,c=min(L,key=lambda x:st.get(tuple(x),0)); lo=st.get((a,c),0)
    op,l,s=c.split(','); p,q=build(a,int(op),l,s)
    with contextlib.redirect_stdout(io.StringIO()): r,R=sweep(a,[(p,q)],lo,lo+80,1,0)
    k=min(range(len(r)),key=lambda i:r[i]); best[a,c]=min(best.get((a,c),(9999,0)),(r[k],lo+k)); st[a,c]=lo+80
    if r[k]==0:
        open(S+'/qs_%s.txt'%a,'w').write('%s %d %s\n'%(c,lo+k,R[k][0])); print(a,'EXACT',c,lo+k,flush=True)
    open(P_,'w').write(''.join('%s %s %d %d %d\n'%(*x,st[x],*best[x]) for x in sorted(st)))
