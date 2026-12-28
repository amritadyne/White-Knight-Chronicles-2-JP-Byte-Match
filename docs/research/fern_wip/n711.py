import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n710 import *
OP='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILL\n'
h=open('include/wkc2_xstring.h').read(); FI='  Bs(u32 n, E c) { tidy(); assign(n, c); }\n'
def hd(ct): return h.replace(FI,'  Bs(u32 n, E c) { %s assignk(n, c); }\n  Bs& assignk(u32 n, E c) { if (n == (u32)-1) ((Xb*)this)->xlen(); if (grow(n)) { chassign(0, n, c); eos(n); } return *this; }\n'%ct)
L1='if (p[o] == p[0]) ++nf;'; L2='for (; p[o] != (E)0 && p[o] != p[0]; ++o) ;'; L3='else if (p[o += col] == p[0] || p[o] == (E)0)'
DC='    bool pre = false;\n    u32 o = 0, fi = 0;\n'; AT="s.at(fi) = (char)(col < 127 ? col : 127); an = (int)fi;"; AU='|| p[o] != *f) s.at(fi) = (char)(col < 127 ? col : 127);'
A1={'0':L1,'1':'if (p[0] == p[o]) ++nf;','2':'if (eqe(p[o], p[0])) ++nf;','3':'if ((const E&)p[o] == *(const E*)p) ++nf;'}
A2={'0':L2,'1':'for (; p[o] != (E)0 && p[0] != p[o]; ++o) ;','2':'for (; p[o] != (E)0 && !eqe(p[o], p[0]); ++o) ;'}
A3={'0':L3,'1':'else if (p[0] == p[o += col] || p[o] == (E)0)'}
AD={'0':DC,'1':'    u32 o = 0, fi = 0; bool pre = false;\n','2':'    u32 o = 0; bool pre = false; u32 fi = 0;\n','3':'    u32 fi = 0; bool pre = false; u32 o = 0;\n','4':'    bool pre = false; u32 fi = 0, o = 0;\n','5':'    u32 fi = 0, o = 0; bool pre = false;\n'}
EQE='static inline bool eqe(const E& a, const E& b) { return a == b; }\n'
def gen(a,E,px,o,ct,wh=''):
  J=[]
  for ks in itertools.product(A1,A2,A3,AD):
    def gf(x):
      for s,d in ((L1,A1[ks[0]]),(L2,A2[ks[1]]),(L3,A3[ks[2]]),(DC,AD[ks[3]])): assert s in x; x=x.replace(s,d)
      return EQE+x
    t,sy=mk(a,E,px=px,opt=OP+o,gf=gf); J.append((t.replace('#include "wkc2_xstring.h"',hd(ct)),''.join(ks)))
  r=run(a,sy,J,['-O2']); print(r[:4],r[-1]); open(S+'/lt_%s.cpp'%a,'w').write(J[r[0][2]][0]); return J,sy
if __name__=='__main__':
  gen('0104b6ac','char',0,'#define XS_TIDY_CALL\n','tidy();')
  gen('0104e458','char',0,'#define XS_TIDY_CALL\n','T::tidy(this, false, 0);')
  gen('0102fb0c','u16',1,'','tidy();')
