import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape
a='01032ea0'; sy='_ZNK11Tp_01032ea06do_putE11Oi_01032ea0PvtPKvcc'
T='''#include "wkc2.h"
#include "wkc2_xstring.h"
typedef u16 E;
extern "C" u32 stf_A(char* b, u32 n, const char* f, const void* t, const void* nm) __asm__("fn_00bc0764");
extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_A(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
struct Sb_A { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c);
  char p4[32]; E** ip; char p28[12]; E** ie;
  int pn() const { return *ip != 0 ? (int)(*ie - *ip) : 0; } E* pi() { return (*ip)++; }
  int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); } static int ti(const E& c) { return c; } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Oi_A { bool f; Sb_A* b; Oi_A& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; } Oi_A& operator*() { return *this; } Oi_A& operator++() { return *this; } Oi_A& operator++(int) { return *this; } };
struct Tp_A { void* v; u32 r; int tn[21]; void* cv; Oi_A do_put(Oi_A d, void* io, E fill, const void* t, char sp, char mod) const; };
Oi_A Tp_A::do_put(Oi_A d, void* io, E fill, const void* t, char sp, char mod) const {
  char f[] = "!%x\\0";
  @D
  if (mod == 0) f[2] = sp; else { f[2] = mod; f[3] = sp; }
  for (u32 n = 16; ; n *= 2) { s.appendi(n, char()); if (0 < (c = stf_A(s.my(), s.size(), f, t, &tn))) break; }
  @L
}
// as .@S A
'''
DD=['u32 c; Bs<char> s;','Bs<char> s; u32 c;']
SW={'0':'switch (n = m2w_A(&w, p, c, &st, cv)) { case -2: case -1: @X case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; }',
'1':'n = m2w_A(&w, p, c, &st, cv); switch (n) { case -2: case -1: @X case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; }',
'2':'switch (n = m2w_A(&w, p, c, &st, cv)) { case -2: case -1: @X case 0: if (w == 0) n = (int)sl_(p) + 1; default: *d = w; ++d; }'}
LL={'0':'Mb st; const char* p = s.my(); int n; E w; for (++p, --c; 0 < c; p += n, c -= n) { @W } return d;',
'1':'E w; Mb st; const char* p = s.my(); int n; for (--c, ++p; 0 < c; c -= n, p += n) { @W } return d;',
'2':'E w; const char* p = s.my(); int n; Mb st; for (++p, --c; 0 < c; p += n, c -= n) { @W } return d;',
'3':'const char* p = s.my(); Mb st; int n; E w; while (0 < --c) { } return d;','4':'Mb st; const char* p = s.my(); --c; ++p; for (; 0 < c; ) { int n; E w; @W p += n; c -= n; } return d;'}
J=[]
def mk(d,l,sw,x):
  t=T.replace('@D',DD[d]).replace('@L',LL[l]).replace('@W',SW[sw]).replace('@X',x).replace('@S',sy)
  return t.replace('_A','_'+a).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a))
for d,l,sw,(xn,x) in itertools.product((0,1),'0124',SW,(('r','return d;'),('g','goto e;'))):
  t=mk(d,l,sw,x)
  if xn=='g': t=t.replace(' return d;\n}',' e: return d;\n}')
  J.append((t,str(d)+l+sw+xn))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:12]); print(r[-1]); open(S+'/tw.cpp','w').write(J[r[0][2]][0])
