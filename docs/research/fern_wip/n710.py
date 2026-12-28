"_Getloctxt: 0102fb0c (wide), 0104b6ac / 0104e458 time_get::do_get_monthname / weekday (narrow)"
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n703 import *; import n704
def it(a,E,px):
  t=G0=n704.G if E=='char' else n704.wide('0',('Z <= *f && *f <= Z + 9',"*f - Z + '0'"),'const E&')
  o='0104beb8' if E=='char' else '0102dda8'; t=t.replace(o,a); i=t.index('struct Sb_'); j=t.index('\nextern "C" int sto_'); t=t[i:j]
  if not px: t=t.replace('  E peekx() const __asm__("fn_0102b3c0");\n','').replace('peekx','peek')
  return t
GL='''static inline int gl(Ii_A& f, Ii_A& l, u32 nf, const E* p) {
  for (u32 o = 0; p[o] != (E)0; ++o) if (p[o] == p[0]) ++nf;
  Bs<char> s@C;
  int an = -2;
  for (u32 col = 1; ; ++col, ++f, an = -1) {
    bool pre = false;
    u32 o = 0, fi = 0;
    for (; fi < nf; ++fi) {
      for (; p[o] != (E)0 && p[o] != p[0]; ++o) ;
      if (s.at(fi) != 0) o += s.at(fi);
      else if (p[o += col] == p[0] || p[o] == (E)0) { s.at(fi) = (char)(col < 127 ? col : 127); an = (int)fi; }
      else if (f.eq(l) || p[o] != *f) s.at(fi) = (char)(col < 127 ? col : 127);
      else pre = true;
    }
    if (!pre || f.eq(l)) break;
  }
  return an;
}
'''
def mk(a,E,C='(nf, 0)',opt='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILL\n',px=0,gf=lambda x:x,D='  Bs(u32 n, E c) { tidy(); assignk(n, c); }\n  Bs& assignk(u32 n, E c) { if (n == (u32)-1) ((Xb*)this)->xlen(); if (grow(n)) { chassign(0, n, c); eos(n); } return *this; }\n'):
  g=GL.replace('@C',C)
  if E=='u16':
    sy='_Z11gl_%sR11Ii_%sS0_jPKt'%(a,a); body=g.replace('static inline int gl(','int gl_A(')
  else:
    m='mon' if a=='0104b6ac' else 'wday'
    sy='_ZNK11Tg_%s3getE11Ii_%sS0_RK4Iob_RiP2Tm'%(a,a)
    body=g+'struct Iob_ { u32 a; }; struct Tm { int sec, min, hour, mday, mon, year, wday, yday, isdst; };\nstruct Tg_A { void* v; u32 r; const E* days; const E* mons; int dor; void* cv; Ii_A get(Ii_A f, Ii_A l, const Iob_& io, int& st, Tm* t) const; };\nIi_A Tg_A::get(Ii_A f, Ii_A l, const Iob_& io, int& st, Tm* t) const {\n  int n = gl(f, l, 0, %s);\n  if (n < 0) st |= 2; else t->%s = n >> 1;\n  return f;\n}\n'%('mons' if m=='mon' else 'days',m)
  t='%s#include "wkc2.h"\n#include "wkc2_xstring.h"\ntypedef %s E;\n'%(opt,E)+it(a,E,px)+gf(body)+'// as .%s %s\n'%(sy,a)
  return t.replace('_A','_'+a),sy
if __name__=='__main__':
  h=open('include/wkc2_xstring.h').read(); FI='  Bs(u32 n, E c) { tidy(); assign(n, c); }\n'; assert FI in h
  h2=h.replace(FI,'  Bs(u32 n, E c) { tidy(); assignk(n, c); }\n  Bs& assignk(u32 n, E c) { if (n == (u32)-1) ((Xb*)this)->xlen(); if (grow(n)) { chassign(0, n, c); eos(n); } return *this; }\n')
  for a,E in (('0104b6ac','char'),('0104e458','char'),('0102fb0c','u16')):
    J=[]
    for px in (0,1):
     if E=='char' and px: continue
     for on,o in {'0':'','T':'#define XS_TIDY_CALL\n'}.items():
      t,sy=mk(a,E,px=px,opt='#define XS_MY2\n#define XS_CPYT\n#define XS_EQ\n#define XS_FILL\n'+o); J.append((t.replace('#include "wkc2_xstring.h"',h2),str(px)+on))
    r=shape(a,sy,J,['-O2']); print(a,[x[:2] for x in r][:20],str(r[-1])[:300]); open(S+'/lt_%s.cpp'%a,'w').write(J[r[0][2]][0]);open(S+'/lt_%s.sy'%a,'w').write(sy); print(run(a,sy,J,['-O2'])[:2])
