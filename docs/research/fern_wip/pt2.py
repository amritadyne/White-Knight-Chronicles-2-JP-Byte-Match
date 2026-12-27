import pt1
from pt1 import *
o1['E']=o1['E'][1:]
pt1.h=pt1.h.replace('bool f(T* t','''static inline bool g1(const s64& a, const s64& b) { return a > b; }
static inline bool g2(s64 a, s64 b) { if (a > b) return true; return false; }
static inline int g3(s64 a, s64 b) { return a > b ? 1 : 0; }
static inline int g4(s64 a, s64 b) { if (a > b) return 1; return 0; }
static inline bool g5(s64 a, s64 b) { bool r = true; if (a <= b) r = false; return r; }
static inline int g6(s64 a, s64 b) { int r = 1; if (a <= b) r = 0; return r; }
static inline bool g7(const s64* a, const s64* b) { return *b < *a; }
static inline bool g8(const Op* o, s64 t) { return t > o->dl; }
static inline bool g9(const Op* o, s64 t) { return o->dl != 0 && t > o->dl; }
bool f(T* t''')
A=['g1(*tm, o->dl)','g2(*tm, o->dl)','g3(*tm, o->dl)','g4(*tm, o->dl)','g5(*tm, o->dl)','g6(*tm, o->dl)','g7(tm, &o->dl)','g8(o, *tm)','(*tm > o->dl)','(*tm > o->dl ? 1 : 0)','(bool)(*tm > o->dl)']
o1['P']=[]
for x in A:
  for f_ in ('if (pri == 0 || cnt == 0) return false; if (!unlikely(%s)) return false; @R','if (pri == 0 || cnt == 0) return false; if (!__builtin_expect(%s, 0)) return false; @R','if (pri == 0 || cnt == 0) return false; bool l; l = %s; if (likely(!l)) return false; @R','if (pri == 0 || cnt == 0) return false; int l = %s; if (!unlikely(l)) return false; @R','if (pri == 0 || cnt == 0) return false; bool l = false; if (%s) l = true; if (!unlikely(l)) return false; @R','if (pri == 0 || cnt == 0) return false; bool l = true; if (!%s) l = false; if (!unlikely(l)) return false; @R','if (pri == 0 || cnt == 0 || !unlikely(%s)) return false; @R','if (pri == 0 || cnt == 0) return false; if (likely(!%s)) return false; @R','if (pri && cnt && unlikely(%s)) { @R } return false;'):
    o1['P'].append(f_%x)
if __name__=='__main__': desc(a,o1,g1,90)
