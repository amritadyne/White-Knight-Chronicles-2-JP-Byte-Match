from gmk import *
import itertools
s0=open(S+'/cz.cpp').read()+'\n// as ._Z11fn_0104ebb4PK11Co_0104ebb4PKcS3_ 0104ebb4\n'; init('0104ebb4',s0)
Z='__SIZE_TYPE__'
i=s0.index('Bs<E> fn_0104ebb4('); PRE=s0[:i]; C='lxfrm(s.my(), s.my() + s.size(), f, l, t->h)'
FN='Bs<E> fn_0104ebb4(const Co_0104ebb4* t, const E* f, const E* l) {\n  %s c; Bs<E> s;\n  %s\n  s.resize(c);\n  return s;\n}\n// as ._Z11fn_0104ebb4PK11Co_0104ebb4PKcS3_ 0104ebb4\n'
LP={'a':'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (s.size() < c) continue; break; }'%C,'b':'for (c = l - f; 0 < c; ) { s.resize(c); if ((c = %s) <= s.size()) break; }'%C,
'c':'for (c = l - f; 0 < c; ) { s.resize(c); K k = %s; c = k; if (s.size() < k) continue; break; }'%C,'d':'for (c = l - f; 0 < c; ) { s.resize(c); K k = %s; c = k; if (k <= s.size()) break; }'%C,'e':'for (c = l - f; 0 < c; ) { s.resize(c); c = %s; if (c <= s.size()) break; }'%C}
def mk(ct,rt,lt,lp): return PRE.replace('static inline u32 lxfrm(','static inline %s lxfrm('%rt)+FN%(ct,LP[lp].replace('K k',lt+' k'))
if __name__=='__main__':
  J=[]
  for ct in ('u32',Z,'int','s64'):
    for rt in ('u32',Z,'int'):
      for lp in LP:
        for lt in (('u32',Z,'int') if lp in 'cd' else ('u32',)): J.append((mk(ct,rt,lt,lp),(ct[:3],rt[:3],lp,lt[:3])))
  ev(J,out='co1',top=10)
