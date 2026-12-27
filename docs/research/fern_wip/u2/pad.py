# pad.py ADDR LO HI [src]: number of declarations placed before a function -> distance (GCC walks variables in declaration-number order)
from shp import *
import sys,collections
def cut(z,a):
    m=[x for x in re.finditer(r'(?m)^[^\n#;=]*\bfn_%s\([^;\n]*\) \{'%a,z)][-1]; i=m.start(); eol=z.index('\n',i)
    if z[i:eol].rstrip().endswith('}'): return i,eol+1
    return i,z.index('\n}\n',i)+3
def sweep(z,a,L):
    i,j=cut(z,a); T=bat.target(a)
    V=[z[:i]+''.join('extern int d%d;'%q for q in range(n))+'\n'+z[i:j] for n in L]
    with ThreadPoolExecutor(4) as p: R=dict(p.map(comp1,enumerate(V)))
    D=collections.defaultdict(list)
    for k,n in enumerate(L):
        x=R[k].get('.fn_'+a); D[bat.sc(T,bat.norm(bat.parse('\n'.join(x)))) if x else 9999].append(n)
    return sorted(D.items())
if __name__=='__main__':
    z=open(sys.argv[4] if len(sys.argv)>4 else S+'/dl_ffi/dl.c').read()
    for s,l in sweep(z,sys.argv[1],range(int(sys.argv[2]),int(sys.argv[3])))[:6]: print(s,l[:20])
