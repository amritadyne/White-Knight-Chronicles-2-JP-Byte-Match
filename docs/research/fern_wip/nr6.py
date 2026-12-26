import re,itertools; from ng5 import *
from par import par
F.clear()
HA=SA+'''extern "C" { void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6b7a8(void*); void* fn_00c85ea8(void*, char); int fn_00bcdc70(const char*, const char*, unsigned long); int fn_00b876b8(void*, void*, const char*, bool); int fn_00b86e78(void*, void*, const char*, bool, bool); }
extern char co[] __asm__("lbl_01552ac0");
#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\\n"), "Equation [ "), e " ]\\n"), "File [ "), fl), " ]\\n"), "Line [ "), ln), " ]\\n")
#define CH(c, e, l) if (!(c)) { ASS(e, "d:/project", l); for (;;) {} }
'''
C0='CH(p, "p_re", 684) CH(s, "p_bin", 685) '
A1='r = fn_00b876b8(p, q, s, b);'; A2='r = fn_00b86e78(p, q, s, b, m == 2);'
PR='fn_00c6b7a8(fn_00c85ea8(fn_00c85ea8(fn_00c85ea8(fn_00c85ea8(co, s[0]), s[1]), s[2]), s[3])); fn_00c6b7a8(fn_00c61740(co, "x4320"));'
E2='if (r == -1) fn_00c6b7a8(fn_00c61740(co, "x4392")); return r;'
for m,mm in (('int','i'),('u32','j')):
 for ini in ('int r = -1; ','int r; '):
  for x in ('if (fn_00bcdc70(s, "GTF", 3) == 0) { %s } else if (fn_00bcdc70(s, "DDS", 3) == 0) { %s } else { %s %s } %s'%(A1,A2,PR,'' if '-1' in ini else 'r = -1;',E2),'if (!fn_00bcdc70(s, "GTF", 3)) %s else if (!fn_00bcdc70(s, "DDS", 3)) %s else { %s %s } %s'%(A1,A2,'' if '-1' in ini else 'r = -1;',PR,E2)):
   for ct in (C0,C0.replace('CH(p,','CH(p != 0,').replace('CH(s,','CH(s != 0,')):
    C('00b87b1c','PvS_%sPKcb'%mm,HA+'int f(void* p, void* q, %s m, const char* s, bool b) { %s%s%s }'%(m,ct,ini,x))
if __name__=='__main__': par('00b87b1c',F['00b87b1c'],60)
