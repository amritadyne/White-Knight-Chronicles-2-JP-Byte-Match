"_Getint: 0104beb8 narrow, 0102dda8 wide"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape
from n670 import IT,EQ
MB='''struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
'''
T='''#include "wkc2.h"
typedef @E E;
@I
extern "C" int sto_A(const char* s, char** e, int base, int* err) @N__asm__("fn_00b93d04");
@X
struct Tg_A { void* v; u32 r; int pad[3]; void* cv; int getint(Ii_A& f, Ii_A& l, int lo, int hi, int& v) const; };
int Tg_A::getint(Ii_A& f, Ii_A& l, int lo, int hi, int& v) const {
  @B
}
// as .@S A
'''
B='''char ac[32]; char* ep; int er = 0; char* p = ac; char c;
  if (f.ne(l)) { if ((c = @G) == '+') { *p++ = '+'; ++f; } else if (c == '-') { *p++ = '-'; ++f; } }
  bool sd = false;
  for (; f.ne(l) && @G == '0'; ++f) sd = true;
  if (sd) *p++ = '0';
  for (char* const pe = &ac[31]; f.ne(l) && '0' <= (c = @G) && c <= '9'; ++f, sd = true) if (p < pe) *p++ = c;
  if (!sd) p = ac;
  *p = 0;
  int an = sto_A(ac, &ep, 10, &er);
  int st = 0;
  if (f.eq(l)) st |= 1;
  if (ep == ac || er != 0 || an < lo || hi < an) st |= 2; else v = an;
  return st;'''
NE='  bool ne(const Ii_A& r) const { return !eq(r); }\n'
def mk(a,E,b,G='*f',N='',X='',it=None):
  sy='_ZNK11Tg_%s6getintER11Ii_%sS1_iiRi'%(a,a); i0=it or IT[E]; i=i0.index('  Ii_A& operator++'); i0=i0[:i]+EQ+NE+i0[i:]
  t=T.replace('@B',b).replace('@G',G).replace('@E',E).replace('@I',i0).replace('@N',N).replace('@X',X).replace('@S',sy); t=re.sub(r'(?<=[a-z])_A\b','_'+a,t); return re.sub(r' A\n$',' '+a+'\n',t),sy
if __name__=='__main__':
  a='0104beb8'; J=[]
  for N in ('','throw() '):
   for dn,d in {'0':'char ac[32]; char* ep; int er = 0; char* p = ac; char c;','1':'char ac[32]; int er = 0; char* p = ac; char* ep; char c;','2':'char ac[32]; char* p = ac; char* ep; char c; int er = 0;'}.items():
    t,sy=mk(a,'char',B.replace('char ac[32]; char* ep; int er = 0; char* p = ac; char c;',d),N=N); J.append((t,dn+N[:1]))
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:10],str(r[-1])[:200]); open(S+'/gi_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/gi_%s.sy'%a,'w').write(sy); print(run(a,sy,J,['-O2'])[:2])
