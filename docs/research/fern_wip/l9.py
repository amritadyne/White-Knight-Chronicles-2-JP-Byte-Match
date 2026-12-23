import l3; from l3 import *
import l8
from l7 import tm
from pure import pure
F.clear()
l3.LT+=['if (!a) return b != 0; if (!b) return false; int r = fn_00bc97a0(a, b); return r < 0;',
'if (!a && !b) return false; if (!a) return true; if (!b) return false; return fn_00bc97a0(a, b) < 0;',
'bool r; if (!a) r = b != 0; else if (!b) r = false; else r = fn_00bc97a0(a, b) < 0; return r;',
'if (a) return b && fn_00bc97a0(a, b) < 0; return b != 0;',
'return a ? (b ? fn_00bc97a0(a, b) < 0 : false) : b != 0;',
'if (!b) return false; if (!a) return true; if (fn_00bc97a0(a, b) < 0) return true; return false;',
'if (!b) return false; return !a || fn_00bc97a0(a, b) < 0;']
D=['char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); n = 0; p = 0;','if (p && n) fn_00b2e380(p, n); n = 0; p = 0;','rl(p, n); p = 0; n = 0;','if (p) { if (n) fn_00b2e380(p, n); } n = 0; p = 0;']
x='00b0ca50'
for c in range(14):
  for f in 'gl':
    l3.FI[f]=l8.I.replace('EQ','p == o.p')+l8.NF[f]
    s=mk(x,c,f,'0','C').replace('Nd* w = find','It w = find').replace('w == h)','w == en())').replace('return w->v','return w.p->v')
    s=pure(tm(s,3))
    for i,d in enumerate(D):
        t=s.replace(D[0],d)
        if i==2: t=t.replace('struct Bf {','static inline void rl(void* q, u32 m) { if (q && m) fn_00b2e380(q, m); }\nstruct Bf {')
        F.setdefault(x,[]).append(('%d%s%d'%(c,f,i),t))
flags(['-O3'])
if __name__=='__main__':
  for x in F: go(x,F[x],14,60)
