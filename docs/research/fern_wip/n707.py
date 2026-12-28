import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n704 import *
A='0102dda8'; sw=sy.replace(a,A); b=wide('0',('*f >= Z && *f <= Z + 9',"*f - Z + '0'"),'const E&'); J=[]
old="if (*f == mk('+', cv)) { *p++ = '+'; ++f; } else if (*f == mk('-', cv)) { *p++ = '-'; ++f; }"; assert old in b
mkd='static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_0102dda8(&w, &c, 1, &s, cv); return w; }'; assert mkd in b
MK={'0':mkd,'1':mkd.replace('return w;','u16 r = w; return r;'),'2':mkd.replace('return w;','E* q = &w; return *q;'),'3':mkd.replace('return w;','int r = w; return r;'),'4':mkd.replace('static inline u16 mk','static inline E mk0')+'\nstatic inline E mk(char c, void* const& cv) { return mk0(c, cv); }','5':mkd.replace('return w;','{ int k_ = w; k_++; } return w;')}
W={'0':lambda c:"*f == mk('%s', cv)"%c,'a':lambda c:"isc(*f, '%s', cv)"%c,'b':lambda c:"isd(*f, '%s', cv)"%c,'c':lambda c:"ise(f, '%s', cv)"%c,'d':lambda c:"isg(f, '%s', cv)"%c,'e':lambda c:"(k = *f) == mk('%s', cv)"%c,'f':lambda c:"(k = *f, k == mk('%s', cv))"%c,'g':lambda c:"(*f ^ mk('%s', cv)) == 0"%c,'h':lambda c:"(E)*f == (E)mk('%s', cv)"%c,'i':lambda c:"mk('%s', cv) - *f == 0"%c}
X='''static inline bool isc(E a, char c, void* const& cv) { return a == mk(c, cv); } static inline bool isd(const E& a, char c, void* const& cv) { return a == mk(c, cv); }
static inline bool ise(Ii_0102dda8& f, char c, void* const& cv) { return *f == mk(c, cv); } static inline bool isg(Ii_0102dda8& f, char c, void* const& cv) { E a = *f; E b = mk(c, cv); return a == b; }
struct Tg_'''
for m,md in MK.items():
 for k,f in W.items():
  n="if (%s) { *p++ = '+'; ++f; } else if (%s) { *p++ = '-'; ++f; }"%(f('+'),f('-'))
  t=b.replace(old,n).replace(mkd,md).replace('struct Tg_',X,1)
  if k in 'ef': t=t.replace('  char ac[32];','  E k; char ac[32];',1)
  J.append((t,m+k))
r=run(A,sw,J,["-O2"]); print(sorted(x[:2][::-1] for x in r if x[1][0]=="0"));import sys; open(S+"/isg.cpp","w").write(J[4][0])
