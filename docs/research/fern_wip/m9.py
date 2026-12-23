import sys,importlib,sweep
from concurrent.futures import ThreadPoolExecutor
def scores(mod,addr,pat='',n=12,show=0):
    M=importlib.import_module(mod); import re
    L=[v for v in M.F[addr] if re.search(pat,v[0])]
    import os; sweep.flags(['-O3']+os.environ.get('FL','').split())
    with ThreadPoolExecutor(4) as p: r=sorted(p.map(sweep.one,[(addr,700+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda q:q[0])
    print([(q[0],q[1]) for q in r[:n]])
    if r[0][0]==0 and not os.environ.get('FL'): sweep.keep(r[0][2],addr); print('KEPT',addr)
    if show: sweep.show(addr,r[0][2],show)
if __name__=='__main__': scores(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
