import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='01032698'; sy='_ZN11Np_%s4initEv'%a
w=open(S+'/qout/sg_01033270.cpp').read().replace('01033270',a); n=open(S+'/qout/sg_01042f04.cpp').read().replace('01042f04',a)
i=w.index('extern "C" int fn_00b95b68'); j=w.index('static inline char mc('); WH=w[i:j]
LC=re.search(r'struct Lc_[^\n]*\nextern "C" Lc_\w+\* fn_00b90cf0\(\);',n).group(0)
MC={'0':'static inline u16 mcw(char c, u16*, const Cv_A& v) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, v.a); return w; }',
'1':'static inline u16 mcw(char c, u16*, const Cv_A& v) { Mb s; u16 w = 0; m2w_A(&w, &c, 1, &s, v.a); return w; }',
'2':'static inline u16 mcw(char c, u16*, const Cv_A& v) { u16 w; w = 0; Mb s; m2w_A(&w, &c, 1, &s, v.a); return w; }',
'3':'static inline u16 mcw(char c, u16*, const Cv_A& v) { Mb s; u16 w; w = 0; m2w_A(&w, &c, 1, &s, v.a); return w; }'}
MK=w[w.index('static inline u16* mk('):j]
G={'g':'const char*& zz','0':''}
def src(mc,ini,cv,extra=''):
  return '#include "wkc2.h"\n#include "wkc2_xstring.h"\nextern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");\n'+LC+'\n'+WH+MC[mc].replace('_A','_'+a)+'''
struct Li_%s { const char* gf() const { return fn_00b90cf0()->d; } const char* gt() const { return fn_00b90cf0()->e; } };
struct Np_%s { void* v; u32 r; u16* m_8; u16 m_12, m_14; u16* m_16; u16* m_20;
  void tidy() { if (m_8) fn_00bada44(m_8); if (m_16) fn_00bada44(m_16); if (m_20) fn_00bada44(m_20); } void init(); };
'''%(a,a)+INI[ini].replace('@V',cv)+'\n// as .%s %s\n'%(sy,a)
GR='static inline char* mkc(const char* p, char*, const Cv_%s& c) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }\n'%a
B='''void Np_%s::init() {
  Li_%s l; const Lc_%s* p = fn_00b90cf0();
  m_8 = 0; m_16 = 0; m_20 = 0;
  try { m_8 = (u16*)mkc(p->b, (char*)0, @V); m_16 = mk(l.gf(), (u16*)0, @V); m_20 = mk(l.gt(), (u16*)0, @V); } catch (...) { tidy(); throw; }
  m_12 = mcw(p->a[0], 0, @V); m_14 = mcw(p->c[0], 0, @V);
}'''%(a,a,a)
INI={'0':GR+B}
J=[(src(m,'0',c),m+c) for m in MC for c in ('mcv()',)]
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r]); open(S+'/np0.cpp','w').write(J[r[0][2]][0])
