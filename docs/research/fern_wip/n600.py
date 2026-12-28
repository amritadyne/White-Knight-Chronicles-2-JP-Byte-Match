import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape
a='0104e08c'; sy='_ZNK11Tg_0104e08c11do_get_timeE11Ii_0104e08cS0_PvPiS2_'
T='''#include "wkc2.h"
typedef char E;
struct Sb_A { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual int over(int c); virtual int v5(); virtual int v6(); virtual int under(); virtual int uflow();
  char p4[28]; E** ig; char p24[12]; E** pg; char p34[28]; s64* cn; s64* tl;
  @PN
  static int ti(const E& c) { return (unsigned char)c; }
  @GI
  int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }
  int sbumpc() { return 0 < gn() ? ti(*gi()) : uflow(); } };
static inline bool eqi(const int& a, const int& b) { return a == b; } static inline int eof_() { return -1; }
struct Ii_A { Sb_A* b; bool got; E val;
  E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) ((Ii_A*)this)->b = 0; else ((Ii_A*)this)->val = (E)m; ((Ii_A*)this)->got = true; return val; }
  void inc() { if (b == 0 || eqi(eof_(), b->sbumpc())) { b = 0; got = true; } else got = false; }
  E operator*() const { if (!got) peek(); return val; }
  Ii_A& operator++() { inc(); return *this; } };
struct Tg_A { void* v; u32 r; int getint(Ii_A& f, Ii_A& l, int lo, int hi, int& v) const __asm__("fn_0104beb8");
  Ii_A do_get_time(Ii_A f, Ii_A l, void* io, int* st, int* t) const; };
Ii_A Tg_A::do_get_time(Ii_A f, Ii_A l, void* io, int* st, int* t) const {
  @B
}
// as .@S A
'''
PN={'0':'int gn() const { return *ig != 0 ? (int)(*pg - *ig) : 0; } E* gp() const { return *ig; }','1':'int gn() const { return *ig != 0 ? *pg - *ig : 0; } E* gp() const { return *ig; }'}
GI={'0':'E* gi() { --*cn; return (*ig)++; }','1':'E* gi() { ++*cn; ++*tl; return (*ig)++; }','2':'E* gi() { E* p = (*ig)++; ++*cn; ++*tl; return p; }'}
BB={'0':"""*st |= getint(f, l, 0, 23, t[2]);
  if (*st != 0 || *f != ':') *st |= 2;
  else { ++f; *st |= getint(f, l, 0, 59, t[1]);
    if (*st != 0 || *f != ':') *st |= 2;
    else { ++f; *st |= getint(f, l, 0, 59, t[0]); } }
  return f;""",
'1':"""*st |= getint(f, l, 0, 23, t[2]);
  if (*st != 0 || *f != ':') { *st |= 2; return f; }
  ++f; *st |= getint(f, l, 0, 59, t[1]);
  if (*st != 0 || *f != ':') { *st |= 2; return f; }
  ++f; *st |= getint(f, l, 0, 59, t[0]);
  return f;"""}
def mk(p,g,b):
  t=T.replace('@PN',PN[p]).replace('@GI',GI[g]).replace('@B',BB[b]).replace('@S',sy).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a))
  return re.sub(r'(?<=[a-z])_A\b','_'+a,t)
J=[(mk(p,g,b),p+g+b) for p in PN for g in GI for b in BB]
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r]); open(S+'/tg0.cpp','w').write(J[r[0][2]][0])
