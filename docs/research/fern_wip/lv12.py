from lv11 import *
T={}
R='struct hkB { hkB() {} virtual ~hkB() {} }; struct hkR : hkB { u16 m_4, m_6; hkR() : m_6(1) {} virtual ~hkR() {} };\n'
for ci,c in enumerate(('struct SC : hkR { int a; const void* b; const char* c; SC(const char* n, const void* cl, const char* v) __asm__("fn_00cf1fbc"); virtual void f(); };','struct SB : hkR { virtual void f(); }; struct SC : SB { int a; const void* b; const char* c; SC(const char* n, const void* cl, const char* v) __asm__("fn_00cf1fbc"); virtual void f(); };')):
  for a1 in ('reinterpret_cast<const char*>(-1)',):
    for ni,nd in enumerate(('Nd(void (*c)(), void** p) : m_f(c), m_n(h()), m_p(p) { h() = this; }','Nd(void (*c)(), void** p) { m_f = c; m_n = h(); m_p = p; h() = this; }','Nd(void (*c)(), void** p) { m_f = c; m_p = p; m_n = h(); h() = this; }','Nd(void (*c)(), void** p) : m_f(c), m_p(p) { m_n = h(); h() = this; }')):
      for hd in ('extern Nd* g_01557464;',):
        T['00cee480',ci,ni]='#include "wkc2.h"\n'+R+c+'\nextern const void* const g_013557f4[];\nstatic SC s_reg("Havok-6.6.0-r1", g_013557f4, 0);\nSC* sr() { return &s_reg; }\n'.replace('s_reg("Havok-6.6.0-r1", g_013557f4, 0)','s_reg((const char*)-1, g_013557f4, "Havok-6.6.0-r1")')+'struct Nd; extern Nd* g_01557464; extern "C" void fn_00cee2c8();\nstruct Nd { void (*m_f)(); Nd* m_n; void** m_p; static Nd*& h() { return g_01557464; } %s };\nvoid* s_inst;\nNd s_node(fn_00cee2c8, &s_inst);\n'%nd
print(open('/dev/null').read(),end='')
T={k:v.replace('SC(const char* n, const void* cl, const char* v)','SC(const void* cl, int n, const char* v)').replace('s_reg((const char*)-1, g_013557f4,','s_reg(g_013557f4, -1,') for k,v in T.items()}
r=score(T); [print(x) for x in r[:5]]; keep(T,r)
open('build/try/refl/zz.cpp','w').write(T[r[0][1]]+'// as %s 00cee480\n'%H.SYMBOL)
