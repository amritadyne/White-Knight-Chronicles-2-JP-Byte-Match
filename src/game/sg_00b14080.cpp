#include "wkc2.h"
struct Rd_00b14080 { virtual void v0(); virtual void v4(); virtual void v8(); virtual bool v12(int); virtual void v16(); virtual void v20(); virtual int v24(); virtual void v28(); virtual void v32(); virtual void v36(); virtual void v40(); virtual void v44(); virtual void v48(); virtual void v52(); virtual const char* v56(); };
struct Nd_00b14080 { void* m_0; u32 m_4; }; struct Da_00b14080; extern "C" { u32 fn_00b22bbc(void*, const char*); static void __attribute__((noinline)) stub_00b13ec4(Da_00b14080*, Rd_00b14080*, Nd_00b14080*) { __asm__ volatile ("" : : : "memory"); } }
void f_00b14080(Da_00b14080* p, Rd_00b14080* r, Nd_00b14080* n) { n->m_4 = fn_00b22bbc(n->m_0, r->v56()); r->v16(); while (r->v12(0)) { if (r->v24() == 12) stub_00b13ec4(p, r, n); } r->v20(); }
// as ._Z10f_00b14080P11Da_00b14080P11Rd_00b14080P11Nd_00b14080 00b14080
