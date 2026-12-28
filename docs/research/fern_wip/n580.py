import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run; from hv import *
S='/tmp/claude-0/s/551377546439/scratchpad'; a='0105618c'; sy='_ZNK11Tp_0105618c6do_putE11Oi_0105618cPvcPKvcc'
T='''#include "wkc2.h"
#define XS_TIDY_CALL
#include "wkc2_xstring.h"
typedef char E;
extern "C" u32 stf_A(char* b, u32 n, const char* f, const void* t, const void* nm) @X__asm__("fn_00bc0764");
struct Sb_A { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return (unsigned char)c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_A { bool f; Sb_A* b; @CP Oi_A& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_A& operator*() { return *this; } Oi_A& operator++() { return *this; } Oi_A& operator++(int) { return *this; } };
struct Tp_A { void* v; u32 r; void* tn[2]; Oi_A do_put(Oi_A d, void* io, E fill, const void* t, char sp, char mod) const; };
Oi_A Tp_A::do_put(Oi_A d, void* io, E fill, const void* t, char sp, char mod) const {
  @F
  @D
  if (mod == 0) f[2] = sp; else { f[2] = mod; f[3] = sp; }
  for (@N n = 16; ; n *= 2) { s.append(n, E()); if (0 < (c = stf_A(s.my(), s.size(), f, t, &tn))) break; }
  @L
  return d;
}
// as .@S A
'''
FF={'0':'char f[5] = "!%x";','1':'char f[] = "!%x\\0";'}
DD={'0':'u32 c; Bs<E> s;','1':'Bs<E> s; u32 c;'}
LL={'0':'for (const E* p = s.my(); 0 < --c; ) *d++ = *++p;','1':'const E* p = s.my(); for (++p; 0 < --c; ++p) *d++ = *p;','2':'E* p = s.my(); while (0 < --c) { ++p; d = *p; }','3':'for (const E* p = s.my(); 0 < --c; ++d) *d = *++p;','4':'const E* p = s.my(); for (; 0 < --c; ++d) { ++p; *d = *p; }'}
CP={'0':'','1':'Oi_A(const Oi_A& o) : f(o.f), b(o.b) {}'}
J=[]
def mk(f,d,l,cp,x,h=None,n='u32'):
  t=T.replace('@F',FF[f]).replace('@D',DD[d]).replace('@L',LL[l]).replace('@CP',CP[cp]).replace('@X',x).replace('@S',sy).replace('@N',n).replace('_A','_'+a).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a))
  return t.replace(inc,h) if h else t
if __name__=='__main__':
  for f,d,l,cp,x in itertools.product(FF,DD,LL,CP,('','throw() ')): J.append((mk(f,d,l,cp,x),f+d+l+cp+x[:1]))
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:12]); open(S+'/tp.cpp','w').write(J[r[0][2]][0])
