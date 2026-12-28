import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n704 import *
A='0102dda8'; sw=sy.replace(a,A); b=wide('0',('*f >= Z && *f <= Z + 9',"*f - Z + '0'"),'const E&'); J=[]
old="if (*f == mk('+', cv)) { *p++ = '+'; ++f; } else if (*f == mk('-', cv)) { *p++ = '-'; ++f; }"
W={'0':lambda c:"*f == mk('%s', cv)"%c,'a':lambda c:"({ E a_ = *f; E b_ = mk('%s', cv); a_ == b_; })"%c,'b':lambda c:"(a_ = *f, b_ = mk('%s', cv), a_ == b_)"%c,'c':lambda c:"isg(f, '%s', cv)"%c,'d':lambda c:"isg((f), '%s', cv)"%c,'e':lambda c:"same(*f, mk('%s', cv))"%c,'f':lambda c:"same2(*f, mk('%s', cv))"%c}
AIN='static inline __attribute__((always_inline)) bool '
X=AIN+'''isg(const Ii_0102dda8& f, char c, void* const& cv) { E a = *f; E b = mk(c, cv); return a == b; }
'''+AIN+'same(const E a, const E b) { return a == b; }\n'+AIN+'''same2(E a, E b) { E x = a; E y = b; return x == y; }
struct Tg_'''
for k,l in itertools.product(W,W):
  n="if (%s) { *p++ = '+'; ++f; } else if (%s) { *p++ = '-'; ++f; }"%(W[k]('+'),W[l]('-'))
  t=b.replace(old,n).replace('struct Tg_',X,1).replace('  char ac[32];','  E a_, b_; char ac[32];',1); J.append((t,k+l))
  t=b.replace(old,"if (%s) { *p++ = '+'; ++f; } else { if (%s) { *p++ = '-'; ++f; } }"%(W[k]('+'),W[l]('-'))).replace('struct Tg_',X,1).replace('  char ac[32];','  E a_, b_; char ac[32];',1); J.append((t,k+l+'B'))
r=run(A,sw,J,['-O2']); print([x[:2] for x in r[:40]]); open(S+'/gi_%s.cpp'%A,'w').write(J[r[0][2]][0])
