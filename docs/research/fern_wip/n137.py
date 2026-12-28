import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00a41f6c'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('extern "C" u32 fn_'); J=[]
T=['int r = 2; if (e->a != 0 || e->c != 0) r = 0; return r;','if (e->a != 0 || e->c != 0) r = 0; return r;','u32 q; if (e->a != 0) q = 0; else if (e->c != 0) q = 0; else q = 2; return q;','if (e->a != 0) goto ok; if (e->c != 0) goto ok; return 2; ok: return 0;','if (e->a != 0) { ok: return 0; } if (e->c != 0) goto ok; return 2;','if (e->a == 0 && e->c == 0) goto bad; return 0;','if (em(e)) return 2; return 0;','return em(e) ? 2 : 0;','if (!em(e)) return 0; return 2;','if (!em(e)) { return 0; } else return 2;','if (em2(e)) return 2; return 0;','if (!em2(e)) return 0; return 2;','if (fu(e)) return 0; return 2;','if (fu2(e)) return 0; return 2;','if (fu(e)) return 0; goto bad;','if (em2(e)) goto bad; return 0;']
hp='static inline bool em(En* e) { return e->a == 0 && e->c == 0; } static inline int em2(En* e) { if (e->a == 0 && e->c == 0) return 1; return 0; } static inline bool fu(En* e) { return e->a != 0 || e->c != 0; } static inline int fu2(En* e) { if (e->a) return 1; if (e->c) return 1; return 0; }\n'
for t in T:
  for nest in range(4):
    c='__builtin_expect(%s, 0)'
    s1='if (G.m_20 <= a) goto bad; if (G.m_24 <= b) goto bad;' if nest&1 else 'if (G.m_20 <= a) return 2; if (G.m_24 <= b) return 2;'
    p0='int r = 2; ' if ' = r' not in t and 'int r' not in t and 'return r' in t else ''
    b=p0+'if (%s) %s *p = 0; if (G.m_8 != 1) return 5; if (%s) return 5; if (%s) return 5; %s { En* e = &G.m_12[b + a * G.m_24]; *p = e; %s } bad: return 2;'%(c%'!p','goto bad;' if nest&2 else 'return 2;',c%'!G.m_12',c%'!G.m_16',s1,t)
    J.append((x[:i]+hp+'extern "C" u32 fn_00a41f6c(u32 a, u32 b, En** p) { %s }\n'%b,(nest,t)))
sy='fn_'+a; R=run(a,sy,J,['-O2','-fpermissive']); keep(a,sy,'u2',R,J)
a='00e80fb4'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
for c in ('(int)y == c.k','c.k == q','q == c.k','c.p == y','y == c.p','c.eq(y)'):
  y=x.replace('c.k == (int)y',c).replace('struct Ce { u32 a; int k; }','struct Ob; struct Ce { u32 a; union { int k; Ob* p; }; bool eq(const Ob* o) const { return o == p; } }').replace('const Ar& v = x->m_80; for','int q = (int)y; const Ar& v = x->m_80; for')
  J.append((y,c))
sy='_Z10f_%sP2ObS0_'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
