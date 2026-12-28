import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='01032b44'; sy='_Z11fn_01032b44PPK11Fb_01032b44'
CV={'0':'static inline Cv_A mcv() { Cv_A c; c.a = 0; c.b = 0; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }',
'1':'static inline Cv_A mcv() { Cv_A c = {0, 0}; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }',
'2':'static inline Cv_A mcv() { Cv_A c = {0}; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }'}
T='''#include "wkc2.h"
#include "wkc2_xstring.h"
extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
struct Lc_A { char p[44]; char* a; char* b; char* c; char p2[8]; char* d; char* e; };
extern "C" Lc_A* fn_00b90cf0(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv_A { void* a; int b; };
@CV
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_A(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
u16* mk(const char* p, u16*, const Cv_A& c) __asm__("fn_0102b834");
static inline u16 mcw(char c, u16*, const Cv_A& v) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, v.a); return w; }
static inline char* mkc(const char* p, char*, const Cv_A& c) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
struct Li_A { char q[144]; Li_A(const char* s) __asm__("fn_00bb247c"); ~Li_A() __asm__("fn_00bb0f00"); const Lc_A* gl() const { return fn_00b90cf0(); } const char* gf() const { return fn_00b90cf0()->d; } const char* gt() const { return fn_00b90cf0()->e; } Cv_A gv() const { return mcv(); } };
struct Fb_A { u32 m_4; Fb_A(u32 r) : m_4(r) {} virtual ~Fb_A() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
struct B0_A : Fb_A { B0_A(u32 r) : Fb_A(r) {} virtual ~B0_A() {} };
struct Np_A : B0_A { char* m_8; u16 m_12, m_14; u16* m_16; u16* m_20;
  void tidy() { if (m_8) fn_00bada44(m_8); if (m_16) fn_00bada44(m_16); if (m_20) fn_00bada44(m_20); }
  Np_A(u32 r = 0) : B0_A(r) { Li_A l("C"); init(l); } virtual ~Np_A() { tidy(); }
  void init(const Li_A& l) { const Lc_A* p = l.gl(); @Z
  try { m_8 = mkc(p->b, (char*)0, @V); m_16 = mk(l.gf(), (u16*)0, @V); m_20 = mk(l.gt(), (u16*)0, @V); } catch (...) { tidy(); throw; }
  m_12 = mcw(p->a[0], 0, @V); m_14 = mcw(p->c[0], 0, @V); } };
unsigned long fn_A(const Fb_A** p) { if (p != 0 && *p == 0) *p = new Np_A; return 4; }
// as .@S A
'''
ZZ=['m_8 = 0; m_16 = 0; m_20 = 0;','m_8 = m_16 = m_20 = 0;','m_20 = 0; m_16 = 0; m_8 = 0;','m_16 = 0; m_8 = 0; m_20 = 0;']
J=[]
for (cn,c),(zi,z),v in itertools.product(CV.items(),enumerate(ZZ),('mcv()','l.gv()')):
  J.append((T.replace('@CV',c).replace('@Z',z).replace('@V',v).replace('@S',sy).replace('_A','_'+a).replace('// as .%s A'%sy,'// as .%s %s'%(sy,a)),cn+str(zi)+v[0]))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:12]); open(S+'/npc.cpp','w').write(J[r[0][2]][0])
