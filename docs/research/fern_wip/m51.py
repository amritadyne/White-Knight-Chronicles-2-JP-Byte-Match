from m50 import *
import re
def slots(I): return [int(m[1]) for x in I for m in [re.match(r'addi r3,r1,(\d+)',x)] if m]
import sys
a=sys.argv[1] if len(sys.argv)>1 else '00bde430'
T=bat.target(a); print(slots(T))
def rk(fs,nms,k=4):
    def g(t):
        n,s=t; r=compf('fn_'+a,n,s.replace('@','fn_'+a),['-O2'])
        return (bat.sc(T,r[1]),n,len(r[1]),slots(r[1])) if r!='x' else (9999,n,0,[])
    R=sorted(ThreadPool(2).map(g,list(enumerate(fs))))
    for r in R[:3]: print(r,nms[r[1]])
    n=0
    for r in R:
        if r[3]==slots(T) and n<k: print('SL',r,nms[r[1]]); n+=1
    if ERR: print(ERR[0][-300:])
    return R
if __name__=='__main__': rk(fs,nms)
