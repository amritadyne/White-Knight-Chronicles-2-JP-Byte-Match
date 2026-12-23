import os,sys
from mab import F
def main():
    import os,sys,sweep; from concurrent.futures import ThreadPoolExecutor
    sweep.flags(['-O3','-fno-strict-aliasing']); want=sys.argv[1:]
    M=F
    for a,L in M.items():
        if want and a not in want: continue
        with ThreadPoolExecutor(3) as p: r=sorted(p.map(sweep.one,[(a,900+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda q:q[0])
        if r[0][0]==0: sweep.keep(r[0][2],a)
        print(a,r[0][0],r[0][1],r[0][3][:90].replace('\n',' ') if r[0][0]==999 else '','KEPT' if r[0][0]==0 else '',flush=True)
        if r[0][0] and r[0][0]<999 and want: sweep.show(a,r[0][2],40)
