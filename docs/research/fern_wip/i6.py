import i4; I4=dict(i4.F); import h1; H1={k:list(v) for k,v in h1.F.items()}; from fam import *; import fam
from h8 import AVS
flags(['-O3'])
AVS=dict(AVS)
AVS['k']='bool at(const T& x) { if (n < cap) { T* q = d + n; if (q) *q = x; n++; return true; } return false; } void push(const T& x) { if (!at(x)) { rsv(n + 4); at(x); } } '
AVS['l']='bool at(const T& x) { if (n < cap) { T* q = d + n; if (q) { *q = x; } n++; return true; } return false; } bool push(const T& x) { if (n >= cap) rsv(n + 4); return at(x); } '
AVS['m']='void push(const T& x) { if (n < cap) { new (&d[n]) T(x); n++; } else { rsv(n + 4); if (n < cap) { new (&d[n]) T(x); n++; } } } '
AVS['n']='bool push(const T& x) { if (n < cap) { new (&d[n]) T(x); n++; return true; } rsv(n + 4); if (n >= cap) return false; new (&d[n]) T(x); n++; return true; } '
AVS['o']='bool push(const T& x) { if (n >= cap) { rsv(n + 4); if (n >= cap) return false; } new (&d[n]) T(x); n++; return true; } '
for x,src in (('00b20fdc',I4),('00b0bc8c',I4),('00c6e3b8',I4),('00b149d8',I4)):
    import h1
    L=(I4.get(x) or H1.get(x) or [])
    if not L: continue
    go(x,[(l+k,s.replace(fam.AVP,v)) for l,s in L[:4] for k,v in AVS.items() if fam.AVP in s],8,30)
