import pe3
from pe3 import *
O=dict(F); F.clear()
a='00accbb4'; base=list(dict.fromkeys(O[a])); L=[]
for i in (37,39,41,45,47,49,51,53):
    x=base[i]
    L+=[x.replace('likely(s > n)','likely(n < s)'),x.replace('likely(s > n)','unlikely(!(n >= s))'),x.replace('s > n','n < s')]
F[a]=L
a='00ace2e8'; base=list(dict.fromkeys(O[a])); L=[]
for i in (22,10):
    x=base[i]
    for r in (('n <= to','to >= n'),('n <= to','n <= to'),('if (n <= to) to = n - 1;','to = to < n ? to : n - 1;'),('if (n <= to) to = n - 1;','if (!(to < n)) to = n - 1;'),('if (n <= to) to = n - 1;','if (!(n > to)) to = n - 1;')):
        y=x.replace(*r)
        L+=[y,y.replace('p != q','q != p'),y.replace('p == q','q == p')]
F[a]=L
if __name__=='__main__':
    print(base[22][-900:]); run(1500)
