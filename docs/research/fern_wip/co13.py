from co10 import *
from ms import *
IN={'0':lambda b:b,
'r':lambda b:b.replace('return c;','return ({ const u32& q_ = c; q_; });'),
'p':lambda b:b.replace('return c;','return *({ const u32* q_ = &c; q_; });'),
'a':lambda b:b.replace('c += n;','({ u32& q_ = c; q_ += n; });'),
'i':lambda b:b.replace('c += n;','add_(c, n);').replace('static inline u32 lx','static inline void add_(u32& a, u32 b) { a += b; }\nstatic inline u32 lx'),
'n':lambda b:b.replace('u32 c = 0;','u32 c = 0; const u32& q_ = c;').replace('return c;','return q_;'),
'f':lambda b:b.replace('static inline u32 lx','static inline const u32& idr(const u32& a) { return a; }\nstatic inline u32 lx').replace('return c;','return idr(c);'),
's':lambda b:b.replace('u32 c = 0;','struct { u32 c; } w; w.c = 0;').replace('c += n','w.c += n').replace('return c;','return w.c;'),
'm':lambda b:b.replace('c += n;','c += n;').replace('if (n1 < n)','if (({ const u32& q_ = n; n1 < q_; }))')}
if __name__=='__main__':
  J=[]
  for i,g in IN.items():
    for l in 'akw':
      for c in '12368':
        for r in '0bfa':
          for ft in '0i': J.append(((HP+g(b_)+FT[ft].replace('@@',lv(l,c))).replace(RO,RZ[r]),i+l+c+r+ft))
  print(len(J)); s=evm(J,top=12,out='co13'); msd(s); show(s,w=160)
