from lv import *
import pickle
T={}; I='#include "wkc2.h"\ntypedef __vector float V4;\n'
for i,cc in enumerate(('hkV() {} hkV(const hkV& o) { q = o.q; }','')):
  for j,m in enumerate(('struct M3 { hkV c[3]; };','struct M3 { hkV a, b, c; };','struct M3 { hkV c[3]; M3(const M3& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; } };','struct M3 { hkV a, b, c; M3(const M3& o) : a(o.a), b(o.b), c(o.c) {} };')):
    for k,g in enumerate(('extern const float g_14328c0[4];\nextern const float g_14328d0[12];','static const float g_14328c0[4] __attribute__((aligned(16))) = {1};\nstatic const float g_14328d0[12] __attribute__((aligned(16))) = {0, 1};')):
      for r in ('(const hkV&)g_14328c0','*(const hkV*)g_14328c0'):
        T['00c897d8',i,j,k,r[:2]]=I+'struct hkV { V4 q; %s };\n%s\n%s\nextern const hkV hkI; extern const M3 hkJ;\nconst hkV hkI = %s;\nconst M3 hkJ = %s;\n'%(cc,m,g,r,r.replace('hkV','M3').replace('8c0','8d0'))
R='struct hkB { %s virtual ~hkB() {} }; struct hkR : hkB { u16 m_4, m_6; hkR() : m_6(1) {} virtual ~hkR() {} };\n'
for x in ('hkB() {}',):
  for y in ('struct NA : hkR { void* m_8; NA() : m_8(0) {} virtual void f(); };','struct NC : hkR { void* m_8; NC(void* p) : m_8(p) {} virtual void f(); }; struct NA : NC { NA() : NC(0) {} virtual void f(); };','struct NC : hkR { void* m_8; NC(void* p) : m_8(p) {} virtual void f(); }; struct NA : NC { NA() : NC(0) {} virtual void f(); virtual ~NA() {} };'):
    for z in ('static NA a; NA* ga() { return &a; }','extern NA a; NA a;'):
      T['00dd3164',y[7:9],len(y),z[:3]]='#include "wkc2.h"\n'+R%x+y+'\n'+z+'\n'
  for z in ('struct Nd { void (*f)(); Nd* n; void* p; Nd(void* q) : f(cb), n(%s), p(q) { h = this; } static Nd* h; static void cb(); };'%h for h in ('h',)):
    pass
pickle.dump(T,open(sys.argv[0]+'.pk','wb'))
for x in score(T)[:12]: print(x)
