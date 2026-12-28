"num_put<u16>::do_put(double / long double)"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape; import bat
T='''#include "wkc2.h"
typedef u16 E;
extern "C" int spf_A(char* b, const char* f, ...) @N__asm__("fn_00b98e08");
struct Oi_A { bool f; void* b; };
struct Io_A { u32 v[4]; int fl; int pr; };
@H
struct Np_A { void* v; u32 r;
  Oi_A fput(Oi_A d, Io_A& io, E fill, const char* b, u32 bp, u32 ap, u32 tz, u32 n) const __asm__("fn_01040308");
  Oi_A do_put(Oi_A d, Io_A& io, E fill, double v) const; };
Oi_A Np_A::do_put(Oi_A d, Io_A& io, E fill, double v) const {
  @B
}
// as .@S A
'''
def leafs(c):
  "the 0x20 / 0x10 choice for one conversion"
  a='spf_A(b, "%{}.*%s", s, v)'%c
  return a
def fm(order,inv,c):
  A,B=('0x20','0x10') if order==0 else ('0x10','0x20')
  f=lambda s:'return spf_A(b, "%%%s.*%s", s, v);'%(s,c)
  one,two=('+','#') if order==0 else ('#','+')
  if inv==0: return 'if (fl & %s) { if (fl & %s) %s else %s } else { if (fl & %s) %s else %s }'%(A,B,f('+#'),f(one),B,f(two),f(''))
  if inv==1: return 'if (!(fl & %s)) { if (!(fl & %s)) %s else %s } else { if (!(fl & %s)) %s else %s }'%(A,B,f(''),f(two),B,f(one),f('+#'))
  if inv==2: return 'if (!(fl & %s)) { if (fl & %s) %s else %s } else { if (fl & %s) %s else %s }'%(A,B,f(two),f(''),B,f('+#'),f(one))
def H(order,inv,o3):
  F,Sc,G=fm(order,inv,'f'),fm(order,inv,'e'),fm(order,inv,'g')
  b={0:'int ff = fl & 0x3000; if (ff == 0x2000) { %s } else if (ff == 0x1000) { %s } else { %s }'%(F,Sc,G),1:'switch (fl & 0x3000) { case 0x2000: { %s } case 0x1000: { %s } default: { %s } }'%(F,Sc,G)}[o3]
  return 'static inline int fmt_A(char* b, int fl, int s, double v) { %s }'%b
PR={'0':'int pr = io.pr <= 0 && !(io.fl & 0x2000) ? 6 : io.pr; int sg = 36 < pr ? 36 : pr; pr -= sg; ','1':'int pr = io.pr <= 0 && !(io.fl & 0x2000) ? 6 : io.pr; int sg = pr < 36 ? pr : 36; pr -= sg; '}
MID='if ((io.fl & 0x3000) == 0x2000) { bool ng = v < 0; if (ng) v = -v; for (; 1e35 <= v && bp < 5000; bp += 10) v /= 1e10; if (0 < v) for (; 10 <= pr && v <= 1e-35 && ap < 5000; ap += 10) { v *= 1e10; pr -= 10; } if (ng) v = -v; } '
sy=lambda a:'_ZNK11Np_%s6do_putE11Oi_%sR11Io_%std'%(a,a,a)
def mk(a,o,i,o3,p,q,N=''):
  b='char b[108]; '+PR[p]+'u32 bp = 0; u32 ap = 0; '+MID
  b+={0:'return fput(d, io, fill, b, bp, ap, pr, fmt_A(b, io.fl, sg, v));',1:'int n = fmt_A(b, io.fl, sg, v); return fput(d, io, fill, b, bp, ap, pr, n);'}[q]
  t=T.replace('@H',H(o,i,o3)).replace('@B',b).replace('@N',N).replace('@S',sy(a)); t=re.sub(r'(?<=[a-z])_A\b','_'+a,t); return re.sub(r' A\n$',' '+a+'\n',t)
if __name__=='__main__':
  a='01041e90'; print(sum(x!=y for x,y in zip(bat.target('01041e90'),bat.target('01042300'))))
  J=[(mk(a,o,i,o3,p,q,N),'%d%d%d%s%d%s'%(o,i,o3,p,q,N[:1])) for o in (0,1) for i in (0,1,2) for o3 in (0,1) for p in '01' for q in (0,1) for N in ('','throw() ')]
  r=shape(a,sy(a),J,['-O2']); print([x[:2] for x in r][:10],str(r[-1])[:200]); open(S+'/np_%s.cpp'%a,'w').write(J[r[0][2]][0]); print(run(a,sy(a),[J[x[2]] for x in r[:30]],['-O2'])[:2])
