import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n704 import *
A='0102dda8'; sw=sy.replace(a,A); b=wide('0',('*f >= Z && *f <= Z + 9',"*f - Z + '0'"),'const E&'); J=[]
old="if (*f == mk('+', cv)) { *p++ = '+'; ++f; } else if (*f == mk('-', cv)) { *p++ = '-'; ++f; }"; assert old in b
W={'a':lambda c:"eqe(*f, mk('%s', cv))"%c,'b':lambda c:"eqe(mk('%s', cv), *f)"%c,'c':lambda c:"eqv(*f, mk('%s', cv))"%c,'d':lambda c:"eqv(mk('%s', cv), *f)"%c,'e':lambda c:"!(*f != mk('%s', cv))"%c,'f':lambda c:"(int)*f == (int)mk('%s', cv)"%c,'g':lambda c:"*f - mk('%s', cv) == 0"%c,'h':lambda c:"*f == mkk('%s', cv)"%c,'i':lambda c:"mkk('%s', cv) == *f"%c,'j':lambda c:"*f == mku('%s', cv)"%c,'k':lambda c:"mku('%s', cv) == *f"%c,'l':lambda c:"!*(&(const bool&)(*f != mk('%s', cv)))"%c}
X='''static inline bool eqe(const E& a, const E& b) { return a == b; } static inline bool eqv(E a, E b) { return a == b; }
static inline int mkk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_0102dda8(&w, &c, 1, &s, cv); return w; }
static inline u16 mku(char c, void* const& cv) { union { u16 w; s16 s; } u; u.w = 0; Mb s; m2w_0102dda8(&u.w, &c, 1, &s, cv); return u.w; }
struct Tg_'''
for k,f in W.items():
  n="if (%s) { *p++ = '+'; ++f; } else if (%s) { *p++ = '-'; ++f; }"%(f('+'),f('-'))
  J.append((b.replace(old,n).replace('struct Tg_',X,1),k))
r=run(A,sw,J,['-O2']); print([x[:2] for x in r],r[-1]); open(S+'/gi_%s.cpp'%A,'w').write(J[r[0][2]][0])
