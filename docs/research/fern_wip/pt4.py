import pt2
from pt2 import *
c0={k:v[0] for k,v in o1.items()}
pt1.h=pt1.h.replace('bool f(T* t','static inline bool h1(s64 a, s64 b) { return unlikely(a > b); }\nstatic inline int h2(s64 a, s64 b) { return __builtin_expect(a > b, 0); }\nstatic inline long h3(s64 a, s64 b) { return __builtin_expect(a > b, 0); }\nbool f(T* t')
P=[]
for x in ('h1(*tm, o->dl)','h2(*tm, o->dl)','h3(*tm, o->dl)','unlikely(*tm > o->dl)','__builtin_expect(*tm > o->dl, 0)','__builtin_expect(*tm > o->dl, 1)','__builtin_expect(*tm > o->dl ? 1 : 0, 0)'):
  for t in ('bool l = %s; if (!unlikely(l)) return false;','int l = %s; if (!unlikely(l)) return false;','long l = %s; if (!unlikely(l)) return false;','if (!unlikely(%s)) return false;','if (!unlikely(%s == 1)) return false;','if (unlikely(%s) == 0) return false;','if (!%s) return false;','long l = %s; if (!l) return false;','bool l = %s; if (!l) return false;','bool l = %s; if (likely(l == false)) return false;'):
      P.append('if (pri == 0 || cnt == 0) return false; '+t%x+' @R')
F.clear(); add(a,[g1(dict(c0,P=p)) for p in P]+[g1(dict(c0,P=p.replace('return false; bool','return false; volatile bool') )) for p in P[:1]]); run(1500)
