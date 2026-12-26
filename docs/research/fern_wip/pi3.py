import pi2
from pi2 import *
F.clear()
a='00accbb4'; L=[]
import re
for i in (37,45):
    x=list(dict.fromkeys(O[a]))[i]
    m=re.search(r'if \(likely\(s > n\)\) (\{.*?\}) else (\{.*?\}) \} b = p;',x)
    m=re.search(r'if \(likely\(s > n\)\) (\{[^{}]*\}) else (\{.*?\} ?\}) b = p;',x) or re.search(r'if \(likely\(s > n\)\) (\{[^{}]*\}) else (.*?) b = p;',x)
    A_,B_=m[1],m[2]
    whole=m[0]
    for c in ('if (unlikely(n >= s)) %s else %s b = p;'%(B_,A_),'if (n >= s) %s else %s b = p;'%(B_,A_),'if (!likely(n < s)) %s else %s b = p;'%(B_,A_),'if (likely(n < b->sz)) %s else %s b = p;'%(A_,B_),'if (__builtin_expect(n < s, 1)) %s else %s b = p;'%(A_,B_),'bool k = n < s; if (likely(k)) %s else %s b = p;'%(A_,B_),'if (likely((s64)n < (s64)s)) %s else %s b = p;'%(A_,B_),'if (likely(lt(n, s))) %s else %s b = p;'%(A_,B_),'if (likely(lt(n, b->sz))) %s else %s b = p;'%(A_,B_)):
        y=x.replace(whole,c)
        y=y.replace('struct B {','static inline bool lt(const u32& a, const u32& b) { return a < b; }\nstruct B {',1)
        L+=[y,y.replace('u32 n = used;','const u32 n0 = used; u32 n = n0;')]
F[a]=L
a='00ace2e8'; L=[]
x=[v for v in list(dict.fromkeys(pi2.F.get(a,[]) or [])) ]
import importlib
base=list(dict.fromkeys(O[a]))[22].replace('p == q','q == p').replace('i == j','j == i')
for nn in ('int n = a.n; if (n <= to) to = n - 1;','int n = a.n; if (n > to) ; else to = n - 1;','int n = a.n; int l = n - 1; if (n <= to) to = l;','to = lt(to, a.n) ? to : a.n - 1;','if (!lt(to, a.n)) to = a.n - 1;','if (le(a.n, to)) to = a.n - 1;','if (gt(a.n, to)) ; else to = a.n - 1;','if ((int)a.n <= to) to = a.n - 1;','to = a.n > to ? to : a.n - 1;','to = a.n <= to ? a.n - 1 : to;','const int& n = a.n; if (n <= to) to = n - 1;','to = mn(a.n - 1, to);','int n = a.n; to = n > to ? to : n - 1;'):
    for b0 in (base,base.replace('p != q','q != p'),list(dict.fromkeys(O[a]))[22]):
        for tt in ('if (to < 0) to = 0;','to = to < 0 ? 0 : to;','to = to > 0 ? to : 0;'):
            L.append(b0.replace('int n = a.n; if (n <= to) to = n - 1;',nn).replace('if (to < 0) to = 0;',tt).replace('struct E {','static inline bool lt(const int& a, const int& b) { return a < b; }\nstatic inline bool le(int a, int b) { return a <= b; }\nstatic inline bool gt(int a, int b) { return a > b; }\nstatic inline int mn(int a, int b) { return a < b ? a : b; }\nstruct E {',1))
F[a]=L
if __name__=='__main__': run(700)
