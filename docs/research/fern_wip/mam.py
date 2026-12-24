import os,sys
from mab import F
def main():
    import os,sys,sweep; from concurrent.futures import ThreadPoolExecutor
    sweep.flags(os.environ.get('FL','-O3').split()); want=sys.argv[1:]
    M=F
    for a,L in M.items():
        if want and a not in want: continue
        with ThreadPoolExecutor(3) as p: r=sorted(p.map(sweep.one,[(a,900+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda q:q[0])
        pad=int(a,16)%16//4
        if pad and 0<r[0][0]<999:
            c=[(l,L2) for l,L2 in [(q[1],dict(L).get(q[1])) for q in r if q[0]<=r[0][0]+3][:12] if L2]
            P='// the function starts at %d mod 16 in the original file\n__asm__(".text\\n'%(pad*4)+'\\tnop\\n'*pad+'");\n'
            with ThreadPoolExecutor(3) as p: r2=sorted(p.map(sweep.one,[(a,980+i,str(l)+'@',P+s) for i,(l,s) in enumerate(c)]),key=lambda q:q[0])
            if r2 and r2[0][0]<r[0][0]: r=r2+r
        if r[0][0]==0: sweep.keep(r[0][2],a)
        print(a,r[0][0],r[0][1],r[0][3][:90].replace('\n',' ') if r[0][0]==999 else '','KEPT' if r[0][0]==0 else '',flush=True)
        if r[0][0] and r[0][0]<999 and want: sweep.show(a,r[0][2],int(os.environ.get('N','40')))
