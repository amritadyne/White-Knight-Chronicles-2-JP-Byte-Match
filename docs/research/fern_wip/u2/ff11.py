import sys; sys.argv=['x','1']
import ff8; from ff8 import *
T=bat.target('0022fb8c'); C2={'-':'if (n < used.count) n = used.count;','g':'if (used.count > n) n = used.count;','nn':'if (n < this->n()) n = this->n();','ng':'if (this->n() > n) n = this->n();','x':'u16 c = used.count; if (n < c) n = c;','q':'n = n < used.count ? used.count : n;','q2':'n = used.count > n ? used.count : n;','mr':'n = maxr(n, used.count);','mv':'n = maxv(n, used.count);','mw':'n = max_(n, used.count);','m3':'n = max_(used.count, n);','c':'const cache_list& u = used; if (n < u.count) n = u.count;'}
ORD={'-':0,'b':1}
J=[(p,r,c,sg) for p in (('A','r','nn2','A',('y','yy','k'),'-','n2','ref','rq','ref'),) for r in ('v','r','r2','r3','r4') for c in C2 for sg in ('u32 n','int n','u16 n')]
def sr(k):
    s=fsrc(k[0]+('v','-','gnr','-',k[1],'ba','i'))
    if s is None: return None
    s=s.replace('grow(max_(used.count, n))','grow(n)').replace('s->grow(max_(s->used.count, n))','s->grow(n)')
    assert C2['-'] in s; s=s.replace(C2['-'],C2[k[2]]).replace('int resize(u32 n)','@').replace('void grow(u32 n)','void grow(%s)'%k[3]).replace('@','int resize(u32 n)')
    return s
def g(k):
    s=sr(k); r=compf('0022fb8c',J.index(k),s,['-O2']); return (9999,0,k[1:]) if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1]),k[1:],s)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(g,J))
    for z in Z[:14]: print(z[:3])
    print(sum(z[0]==9999 for z in Z), famlib.ERR[-1:]); open(S+'/y4.cpp','w').write(Z[0][3])
