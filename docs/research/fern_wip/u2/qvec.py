import sys; A2=sys.argv[1:]; sys.argv=['x']
from qmm import *
def vec(t): return ''.join({'bge':'n','blt':'n','ble':'F','bgt':'F'}.get(t[i+1].split()[0],'?') for i,x in enumerate(t[:-1]) if re.match(r'cmpw cr7,r\d+,r\d+$',x))
def main(a,op,fo,J):
    T=bat.target(a); print(vec(T),'TARGET')
    def g(c):
        r=comp(c[0]*3000+c[1],src2(a,op,fo,*c)); return vec(r[1]),bat.sc(T,r[1]),c
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(g,J))
    D={}
    for v,s,c in R: D.setdefault(v,[]).append((s,c))
    for v in sorted(D,key=lambda v:min(D[v])[0]): print(v,len(D[v]),min(D[v]))
if __name__=='__main__': main(A2[0],A2[1],A2[2],[(n,m) for n in range(0,509,int(A2[3])) for m in range(0,170,int(A2[4]))])
